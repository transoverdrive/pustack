#!/usr/bin/env python3
"""Check a WBS document, compute its schedule, and render it as HTML.

  wbs.py check <wbs.md>
  wbs.py plan  <wbs.md> [--from DATE] [--done R1,P1] [--started B7,A1=DATE] [--issues] [--write]
  wbs.py html  <wbs.md> [--issues] [--out FILE]

The document is the only input. A comment such as <!-- wbs:tasks --> marks the table
that follows it, and columns are read by position, so headings can be in any language.
templates/planning/wbs.md shows every table. plan prints the schedule and changes the
document only with --write. A1=DATE gives the day A1 actually began. --issues reads issue states with gh and never writes to GitHub.
Needs Python 3.9 or later and no packages.
"""

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import random
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ID = r"[A-Z]{1,3}\d+"
MARK = re.compile(r"<!--\s*wbs:(\w+)(?:\s+(\w+)\s+(\S+)(?:\s+pm=(\S+))?)?\s*-->")
SETTINGS = {"title", "goal", "lang", "start", "approvals_per_day", "sessions", "days_off", "first", "repo", "requirements", "requirement_id"}
EMPTY = ("", "-")
WEEKDAY_KEYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
LABELS = {
    "en": dict(
        weekdays=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], columns=["Date", "Starts", "Continues", "To approve"],
        goal="Goal", case="Case", finish="Finish", stages="Stages", schedule="Schedule", features="By feature",
        feature="Feature", arrows="Show all arrows", approval="approval", none="n/a", done="done", dropped="dropped",
        first="After", states="Issue states read at {}",
    ),
    "ko": dict(
        weekdays=list("월화수목금토일"), columns=["날짜", "시작하는 작업", "이어서 하는 작업", "그날 승인할 것"],
        goal="목표", case="경우", finish="완료일", stages="진행 단계", schedule="일정", features="기능별 진행",
        feature="기능", arrows="전체 화살표 보기", approval="승인", none="해당 없음", done="완료", dropped="취소",
        first="먼저", states="Issue 상태를 읽은 시각 {}",
    ),
}


class WbsError(Exception):
    pass


def cells(line):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def ids(text, where):
    found = [] if text in EMPTY else re.split(r"[,\s]+", text.strip())
    bad = [x for x in found if not re.fullmatch(ID, x)]
    if bad:
        raise WbsError(f"{where}: not a task ID: {', '.join(bad)}")
    return found


def positive(text, where):
    if not re.fullmatch(r"[1-9]\d*", text):
        raise WbsError(f"{where}: expected a whole number of 1 or more, got '{text}'")
    return int(text)


def half_days(text, where):
    m = re.fullmatch(r"(\d+(?:\.[05])?)\s*(?:일|d)?", text)
    if not m or float(m[1]) == 0:
        raise WbsError(f"{where}: cannot read duration '{text}'. Write it in steps of 0.5 days")
    return int(float(m[1]) * 2)


def iso_date(text, where):
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        raise WbsError(f"{where}: expected YYYY-MM-DD, got '{text}'") from None


class Task:
    def __init__(self, row, where):
        if len(row) != 9:
            raise WbsError(f"{where}: a task row needs 9 columns, got {len(row)}")
        self.id, self.name, self.stage, features, self.result, deps, duration, approval, self.issue = row
        if not re.fullmatch(ID, self.id):
            raise WbsError(f"{where}: not a task ID: '{self.id}'")
        self.lane = re.match(r"[A-Z]+", self.id)[0]
        self.features = [] if features in EMPTY else [f.strip() for f in features.split(",") if f.strip()]
        self.deps = ids(deps, self.id)
        self.half = half_days(duration, self.id)
        if approval.lower() in ("no", "none", "n/a", "x", "없음", "아니오", "불필요"):
            raise WbsError(f"{self.id}: leave approval empty when none is needed, got '{approval}'")
        self.approval = approval not in EMPTY
        self.issue = "" if self.issue in EMPTY else self.issue
        if self.issue and not re.fullmatch(r"#\d+|https://\S+", self.issue):
            raise WbsError(f"{self.id}: write the issue as #12 or an https:// URL, got '{self.issue}'")


class Wbs:
    def __init__(self, path):
        self.path = Path(path)
        self.text = self.path.read_text(encoding="utf-8")
        self.lines = self.text.split("\n")
        self.tables = {}
        for n, line in enumerate(self.lines):
            m = MARK.fullmatch(line.strip())
            if m:
                self.tables.setdefault(m[1], []).append((n, m.groups()[1:], self._table(n, m[1])))
        for name in ("settings", "lanes", "stages", "tasks", "schedule"):
            if name not in self.tables:
                raise WbsError(f"missing table: <!-- wbs:{name} -->")
        for name, found in self.tables.items():
            if len(found) > 1 and name != "tasks":
                raise WbsError(f"<!-- wbs:{name} --> appears more than once")

        s = self.settings = {r[0]: r[1] for r in self.rows("settings", 2)}
        for key in s.keys() - SETTINGS:
            raise WbsError(f"settings: unknown setting '{key}'")
        for key in ("title", "start", "approvals_per_day", "sessions"):
            if s.get(key, "") in EMPTY:
                raise WbsError(f"settings: '{key}' is required")
        self.start = iso_date(s["start"], "start")
        # The first day the current schedule was computed for. Rows before it record finished or running work.
        planned = self.tables["schedule"][0][1][1]
        self.planned = iso_date(planned, "schedule") if planned else None
        self.afternoon = set(ids(self.tables["schedule"][0][1][2] or "", "schedule"))  # tasks that begin mid-day
        self.repo = "" if s.get("repo", "") in EMPTY else s["repo"]
        if self.repo and not re.fullmatch(r"[\w.-]+/[\w.-]+", self.repo):
            raise WbsError(f"repo: write it as owner/name, got '{self.repo}'")
        if (s.get("requirements", "") in EMPTY) != (s.get("requirement_id", "") in EMPTY):
            raise WbsError("settings: requirements and requirement_id are used together; fill in both or neither")
        self.approvals = positive(s["approvals_per_day"], "approvals_per_day")
        self.sessions = positive(s["sessions"], "sessions")
        self.first = ids(s.get("first", ""), "first")
        self.lang = "en" if s.get("lang", "") in EMPTY else s["lang"]
        if self.lang not in LABELS:
            raise WbsError(f"lang: use one of {', '.join(LABELS)}")
        self.off_days, self.off_dates = set(), set()
        for x in re.split(r"[,\s]+", s.get("days_off", "").strip()):
            if x in EMPTY:
                continue
            if x.lower() in WEEKDAY_KEYS:
                self.off_days.add(WEEKDAY_KEYS.index(x.lower()))
            else:
                self.off_dates.add(iso_date(x, "days_off"))
        if len(self.off_days) == 7:
            raise WbsError("days_off: no working day is left")

        # lane -> (tasks at once, sessions each task takes)
        self.lanes = {}
        for r in self.rows("lanes", 5):
            if r[0] in self.lanes:
                raise WbsError(f"lane '{r[0]}' is listed twice")
            if not re.fullmatch(r"[0-9]+", r[4]):
                raise WbsError(f"lane {r[0]}: sessions per task must be 0 or more")
            self.lanes[r[0]] = (positive(r[3], f"lane {r[0]}"), int(r[4]))
            if int(r[4]) > self.sessions:
                raise WbsError(f"lane {r[0]}: one task takes more sessions than the limit")
        self.stages = [(r[0], r[1]) for r in self.rows("stages", 2)]
        names = [s for s, _ in self.stages]
        for name in names:
            if names.count(name) > 1:
                raise WbsError(f"stage '{name}' is listed twice")

        self.tasks = {}
        for n, _, rows in self.tables["tasks"]:
            for r in rows:
                t = Task(r, f"tasks table at line {n + 1}")
                if t.id in self.tasks:
                    raise WbsError(f"{t.id}: listed twice")
                self.tasks[t.id] = t
        if not self.tasks:
            raise WbsError("no tasks")
        self.cases = self.rows("cases", 3) if "cases" in self.tables else []
        self._read_schedule()

    def _table(self, mark, name):
        n = mark + 1
        while n < len(self.lines) and not self.lines[n].strip():
            n += 1
        block = []
        while n < len(self.lines) and self.lines[n].strip().startswith("|"):
            block.append(self.lines[n])
            n += 1
        if len(block) < 2 or not re.fullmatch(r"[\s|:-]+", block[1]):
            raise WbsError(f"no table follows <!-- wbs:{name} --> at line {mark + 1}")
        return [cells(x) for x in block[2:]]

    def rows(self, name, width):
        for r in self.tables[name][0][2]:
            if len(r) != width:
                raise WbsError(f"{name}: a row needs {width} columns, got {len(r)}: {' | '.join(r)}")
        return self.tables[name][0][2]

    def _read_schedule(self):
        self.begin, self.end, self.twice, self.approve_on = {}, {}, [], []
        for r in self.rows("schedule", 4):
            day = iso_date(r[0].split(" ")[0], "schedule")
            for x in [] if r[1] in EMPTY else [x.strip() for x in r[1].split(",")]:
                m = re.fullmatch(rf"({ID})(?:\(~(?:(\d+)/(\d+)|(\d{{4}}-\d\d-\d\d))\))?", x)
                if not m:
                    raise WbsError(f"schedule {day}: cannot read '{x}'")
                end = iso_date(m[4], f"schedule {day}") if m[4] else day
                if m[2]:
                    try:
                        month, date = int(m[2]), int(m[3])
                        end = dt.date(day.year + ((month, date) < (day.month, day.day)), month, date)
                    except ValueError:
                        raise WbsError(f"schedule {day}: cannot read '{x}'") from None
                if m[1] in self.begin:
                    self.twice.append(m[1])
                self.begin[m[1]], self.end[m[1]] = day, end
            self.approve_on += [(k, day) for k in ids(r[3], f"schedule {day}")]

    def works(self, day):
        return day.weekday() not in self.off_days and day not in self.off_dates

    def workday(self, start, n):
        """The nth working day from start, counting from 0. n = -1 is the one before start."""
        day, step = start, 1 if n >= 0 else -1
        left = n if n >= 0 else -n - 1
        if n < 0:
            day += dt.timedelta(days=-1)
        while True:
            if self.works(day):
                if left == 0:
                    return day
                left -= 1
            day += dt.timedelta(days=step)

    def workdays(self, first, last):
        """How many working days lie in first..last, both included."""
        return sum(self.works(first + dt.timedelta(days=i)) for i in range((last - first).days + 1))

    def fingerprint(self):
        """Identifies everything the schedule is computed from."""
        data = [
            sorted((t.id, sorted(t.deps), t.half, t.approval) for t in self.tasks.values()), sorted(self.lanes.items()),
            self.approvals, self.sessions, sorted(self.first), sorted(self.off_days), sorted(map(str, self.off_dates)),
            [c[1] for c in self.cases],
        ]
        return hashlib.sha256(json.dumps(data).encode()).hexdigest()[:12]

    def structure_errors(self):
        errors, stages = [], {s for s, _ in self.stages}
        for t in self.tasks.values():
            errors += [f"{t.id}: unknown prerequisite {d}" for d in t.deps if d not in self.tasks]
            if t.lane not in self.lanes:
                errors.append(f"{t.id}: no lane {t.lane}")
            if t.stage not in stages:
                errors.append(f"{t.id}: no stage '{t.stage}'")
            if t.issue.startswith("#") and not self.repo:
                errors.append(f"{t.id}: {t.issue} needs 'repo' in the settings")
        errors += [f"first: unknown task {k}" for k in self.first if k not in self.tasks]
        if not errors:
            waiting = {k: set(t.deps) for k, t in self.tasks.items()}
            while True:
                free = [k for k, d in waiting.items() if not d & waiting.keys()]
                if not free:
                    break
                for k in free:
                    del waiting[k]
            if waiting:
                errors.append(f"prerequisites form a cycle among: {', '.join(sorted(waiting))}")
        for c in self.cases:
            try:
                self.case(c[1])
            except WbsError as e:
                errors.append(str(e))
        return errors

    def case(self, text):
        """Reads 'approvals=3 sessions=6 P2+2 T9+1' into limits and extra half days."""
        approvals, sessions, extra = self.approvals, self.sessions, {}
        for x in [] if text in EMPTY else re.split(r"[,\s]+", text):
            limit = re.fullmatch(r"(approvals|sessions)=([1-9]\d*)", x)
            late = re.fullmatch(r"([A-Z]{1,3}\d*)\+(\d+(?:\.5)?)", x)
            if limit and limit[1] == "approvals":
                approvals = int(limit[2])
            elif limit:
                sessions = int(limit[2])
            elif late:
                hit = [k for k, t in self.tasks.items() if late[1] in (k, t.lane)]
                if not hit:
                    raise WbsError(f"case '{text}': no task or lane {late[1]}")
                for k in hit:
                    extra[k] = extra.get(k, 0) + int(float(late[2]) * 2)
            else:
                raise WbsError(f"case '{text}': cannot read '{x}'")
        if any(need > sessions for _, need in self.lanes.values()):
            raise WbsError(f"case '{text}': a lane needs more sessions than the limit")
        return approvals, sessions, extra


def place(w, half, running, deps, after, limits, nudge):
    """Puts tasks into half-day slots, longest remaining chain first. limits=None means no limits."""
    rest = {}

    def chain(k):
        if k not in rest:
            rest[k] = half[k] + max(map(chain, after[k]), default=0)
        return rest[k]

    order = sorted(half, key=lambda k: (k not in running, -chain(k) - nudge.get(k, 0)))
    begin, finish, used, approved, slot = {}, {}, {}, {}, 0
    while len(begin) < len(half):
        for k in order:
            if k in begin or any(finish.get(d, slot) >= slot for d in deps[k]):
                continue
            lane, span = w.tasks[k].lane, range(slot, slot + half[k])
            cap, need = w.lanes[lane]
            if limits and k not in running:
                if any(used.get((lane, x), 0) >= cap for x in span):
                    continue
                if need and any(used.get(("", x), 0) + need > limits[1] for x in span):
                    continue
            end = slot + max(half[k], 1) - 1  # half is 0 when only the approval is left
            if limits and w.tasks[k].approval:
                while approved.get(end // 2, 0) >= limits[0]:
                    end += 1
                approved[end // 2] = approved.get(end // 2, 0) + 1
            for x in span:
                used[lane, x] = used.get((lane, x), 0) + 1
                used["", x] = used.get(("", x), 0) + need
            begin[k], finish[k] = slot, end
        slot += 1
    return begin, finish


def solve(w, half, running, limits, tries):
    """Tries the default order and random variations, and keeps the earliest finish."""
    deps = {k: [d for d in w.tasks[k].deps if d in half and k not in running] for k in half}
    after = {k: [] for k in half}
    for k in half:
        for d in deps[k]:
            after[d].append(k)
    rnd, best = random.Random(7), None
    for i in range(tries):
        nudge = {k: rnd.uniform(0, 6) for k in half} if i else {}
        nudge.update({k: 10**6 for k in w.first})
        begin, finish = place(w, half, running, deps, after, limits, nudge)
        score = (max(finish.values()), sum(finish.values()))
        if best is None or score < best[0]:
            best = (score, begin, finish)
    return best[1], best[2]


def issue_number(w, issue):
    if issue.startswith("#"):
        return int(issue[1:])
    m = re.fullmatch(rf"https://github\.com/{re.escape(w.repo)}/issues/(\d+)/?", issue, re.IGNORECASE)
    return int(m[1]) if m else None


def issue_states(w):
    """Task ID -> 'done', 'dropped', or 'open', from GitHub."""
    repo = w.repo
    if not repo:
        raise WbsError("settings: --issues needs 'repo' as owner/name")
    command = ["gh", "issue", "list", "--repo", repo, "--state", "all", "--limit", "10000", "--json", "number,state,stateReason"]
    try:
        run = subprocess.run(command, capture_output=True, text=True)
    except FileNotFoundError:
        raise WbsError("gh is not installed, so issue states were not read") from None
    if run.returncode:
        raise WbsError(f"gh could not read issues: {run.stderr.strip()}")
    known = {}
    for x in json.loads(run.stdout):
        dropped = x["stateReason"] in ("NOT_PLANNED", "DUPLICATE")  # issues closed long ago have no reason
        known[x["number"]] = "open" if x["state"] != "CLOSED" else "dropped" if dropped else "done"
    states = {}
    for t in w.tasks.values():
        number = issue_number(w, t.issue) if t.issue else None
        if number is not None:
            if number not in known:
                raise WbsError(f"{t.id}: issue #{number} is not in {repo}")
            states[t.id] = known[number]
    return states


def schedule_mark(w, origin, afternoon=()):
    pm = f" pm={','.join(sorted(afternoon))}" if afternoon else ""
    return f"<!-- wbs:schedule {w.fingerprint()} {origin}{pm} -->"


def schedule_table(w, begin, end):
    label = LABELS[w.lang]
    lines = [f"| {' | '.join(label['columns'])} |", "|---|---|---|---|"]

    def until(first, d):
        """12/31 without the year, unless that would be read as an earlier year."""
        near = first.year + ((d.month, d.day) < (first.month, first.day))
        return f"{d.month}/{d.day}" if d.year == near else str(d)

    day, last = min(begin.values()), max(end.values())
    while day <= last:
        starts = [k if end[k] == day else f"{k}(~{until(day, end[k])})" for k in w.tasks if begin[k] == day]
        going = [k for k in w.tasks if begin[k] < day <= end[k]]
        approve = [k for k, t in w.tasks.items() if t.approval and end[k] == day]
        if starts or approve or (going and w.works(day)):
            name = f"{day} ({label['weekdays'][day.weekday()]})"
            lines.append(f"| {name} | {', '.join(starts)} | {', '.join(going)} | {', '.join(approve)} |")
        day += dt.timedelta(days=1)
    return lines


def plan(w, args):
    errors = w.structure_errors()
    if errors:
        raise WbsError("\n".join(errors))
    origin = args.start or w.start
    began = {k: iso_date(d, f"--started {k}") for k, d in re.findall(rf"({ID})=([^,\s]+)", args.started)}
    done, started, states = set(ids(args.done, "--done")), set(ids(re.sub(r"=[^,\s]+", "", args.started), "--started")), {}
    unknown = (done | started) - w.tasks.keys()
    if unknown:
        raise WbsError(f"no such task: {', '.join(sorted(unknown))}")
    if args.issues:
        states = issue_states(w)
        done |= {k for k, s in states.items() if s == "done"}
        dropped = sorted(k for k, s in states.items() if s == "dropped")
        if dropped:
            raise WbsError(f"closed as not planned; remove from the WBS or reopen: {', '.join(dropped)}")
    recorded = {k for k in w.begin.keys() & w.tasks.keys() if w.planned and w.begin[k] < w.planned}
    finished = {k for k in recorded if w.end[k] < w.planned}
    again = (started & finished) - done  # finished before, and now resumed
    reopened = sorted(k for k in finished - done - again if states.get(k) == "open")
    if reopened:
        raise WbsError("\n".join(f"{k}: finished in the schedule, but its issue is open. Add it to --started to resume it or to --done to keep it" for k in reopened))
    finished -= again
    if ((done - finished) | (started - recorded) | again | began.keys()) and not args.start:
        raise WbsError("give the day to replan from with --from YYYY-MM-DD when reporting progress")
    if recorded and origin < w.planned:
        raise WbsError(f"progress is already recorded up to {w.planned}; plan from that day or later")
    future = sorted(k for k, d in began.items() if d >= origin)
    if future:
        raise WbsError(f"--started: the start day must be before {origin}: {', '.join(future)}")
    done |= finished
    started = (started | recorded) - done
    early = sorted(f"{k} needs {d}" for k in done | started for d in w.tasks[k].deps if d not in done)
    if early:
        print("Note: begun before a prerequisite was done:", ", ".join(early), file=sys.stderr)
    late = sorted(k for k in w.begin.keys() & w.tasks.keys() if w.begin[k] < origin and k not in done | started)
    if late:
        print("Note: was due to start earlier, now moved:", ", ".join(late), file=sys.stderr)

    before = w.workday(origin, -1)
    begin, end, half, afternoon = {}, {}, {}, set()
    for k in done:
        end[k] = min(w.end.get(k, before), before)
        begin[k] = min(w.begin.get(k, before), end[k])
    for k, t in w.tasks.items():
        if k in done:
            continue
        half[k] = t.half
        if k in started:
            begin[k] = began.get(k) or min(w.begin.get(k, before), before)
            if k in w.afternoon and w.begin[k] == begin[k]:
                afternoon.add(k)
            used = 2 * w.workdays(begin[k], before) - (k in afternoon)
            half[k] -= used
            if half[k] < 1 and t.approval and w.end.get(k, before) >= origin:
                half[k] = 0  # the work is done and its approval is still due
            elif half[k] < 1:
                raise WbsError(f"{k}: {used / 2:g} days are used up. In the task table, set its duration to that plus the days left. If it did not begin on {begin[k]}, give the actual day with --started {k}=YYYY-MM-DD")
    if not half:
        raise WbsError("no work is left to schedule")

    def finish(limits, extra, tries):
        longer = {k: h + extra.get(k, 0) for k, h in half.items()}
        return solve(w, longer, started, limits, tries)

    first, last = finish((w.approvals, w.sessions), {}, args.tries)
    for k in half:
        begin.setdefault(k, w.workday(origin, first[k] // 2))
        end[k] = w.workday(origin, last[k] // 2)
    afternoon |= {k for k in half if k not in started and first[k] % 2}
    table = schedule_table(w, begin, end)
    print("\n".join(table))
    cases = []
    for name, text, _ in w.cases:
        approvals, sessions, extra = w.case(text)
        slot = max(finish((approvals, sessions), extra, args.tries)[1].values())
        cases.append((name, text, str(w.workday(origin, slot // 2))))
        print(f"{cases[-1][2]}  {name} ({text or 'as planned'})")
    free = max(finish(None, {}, 1)[1].values())
    print(f"\nFinish {max(end.values())}. With no limit on approvals, sessions, or lanes: {w.workday(origin, free // 2)}.")
    print("This is the earliest finish found from estimates, not a promise.")

    if args.write:
        edits = [("schedule", table, schedule_mark(w, origin, afternoon))]
        if cases:
            edits.append(("cases", [f"| {' | '.join(x.replace('|', chr(92) + '|') for x in c)} |" for c in cases], None))
        settings = [f"| start | {origin} |" if r[0] == "start" else None for r in w.rows("settings", 2)]
        edits.append(("settings", settings, None))
        write_tables(w, edits)
        print(f"Wrote the schedule to {w.path}")
    return 0


def write_tables(w, edits):
    """Replaces only the named tables. None in a row list keeps that row as it is."""
    lines = list(w.lines)
    for name, new, mark in sorted(edits, key=lambda e: -w.tables[e[0]][0][0]):
        at, _, rows = w.tables[name][0]
        top = at + 1
        while not lines[top].strip():
            top += 1
        if mark:
            lines[at] = mark
            lines[top + 2 : top + 2 + len(rows)] = new[2:]
        else:
            for i, line in enumerate(new):
                if line is not None:
                    lines[top + 2 + i] = line
    save(w.path, "\n".join(lines))


def save(path, text):
    part = path.with_name(path.name + ".tmp")
    part.write_text(text, encoding="utf-8")
    os.replace(part, path)


def source_hash(w):
    return hashlib.sha256(w.text.encode()).hexdigest()[:12]


def check(w, args):
    failed = []

    def expect(label, bad):
        bad = sorted(set(map(str, bad)))
        if bad:
            failed.append(label)
        print(f"{'FAIL' if bad else 'ok  '}  {label}" + (f": {'; '.join(bad)}" if bad else ""))

    expect("lanes, stages, prerequisites, and cases are valid", w.structure_errors())
    keys = w.tasks.keys()
    expect("the schedule lists every task once", list(keys ^ w.begin.keys()) + w.twice)
    both = keys & w.begin.keys()
    planned = w.planned or w.start
    ahead = {k for k in both if w.begin[k] >= planned}  # earlier rows record what happened, not the estimate
    live = {k for k in both if w.end[k] >= planned}
    # The half days each unfinished task works, and the one it ends in, counted from the first scheduled day.
    base = min(w.begin.values(), default=planned)
    work, finish, length = {}, {}, []
    for k in live:
        first = 2 * w.workdays(base, w.begin[k] - dt.timedelta(days=1)) + (k in w.afternoon)
        work[k] = range(first, first + w.tasks[k].half)
        due = w.workdays(base, w.end[k]) - 1
        finish[k] = max(work[k][-1], 2 * due)  # an approval can wait after the work
        if work[k][-1] // 2 > due or (work[k][-1] // 2 < due and not w.tasks[k].approval):
            half_way = " from midday" if k in w.afternoon else ""
            length.append(f"{k} is {w.tasks[k].half / 2:g} days{half_way} but scheduled for {w.workdays(w.begin[k], w.end[k])}")
    order = [f"{k} starts before {d} ends" for k in ahead & live for d in w.tasks[k].deps if finish.get(d, -1) >= work[k][0]]
    expect("no task starts before its prerequisites end", order)
    expect("scheduled days match durations", length)
    expect("work starts and ends on working days", {k for k in ahead if not (w.works(w.begin[k]) and w.works(w.end[k]))})
    due = {(k, w.end.get(k)) for k in keys if w.tasks[k].approval}
    expect("approvals fall on the day the task ends", {k for k, _ in due ^ set(w.approve_on)})
    per_day = {}
    for _, day in w.approve_on:
        per_day[day] = per_day.get(day, 0) + 1
    expect("daily approvals stay within the limit", {f"{d}: {n}" for d, n in per_day.items() if d >= planned and n > w.approvals})
    used, new = {}, set()
    for k in live:
        lane = w.tasks[k].lane
        if lane not in w.lanes:
            continue
        cap, need = w.lanes[lane]
        for part, limit, cost in ((f"lane {lane}", cap, 1), ("sessions", w.sessions, need)):
            for x in work[k]:
                used[part, limit, x] = used.get((part, limit, x), 0) + cost
                if k in ahead and cost:
                    new.add((part, limit, x))  # running work alone may already be over the limit
    over = {f"{part} on {w.workday(base, x // 2)}" for part, limit, x in new if used[part, limit, x] > limit}
    expect("lanes and sessions stay within their limits", over)
    stale = w.tables["schedule"][0][1][:2] != (w.fingerprint(), str(w.start))
    expect("the schedule was computed from the current tables", ["run plan --write"] if stale else [])

    links = re.findall(r"\]\((?:<([^>#]+)[^>]*>|([^\s)#]+))", re.sub(r"`[^`\n]*`", "", w.text))
    links = {a or b for a, b in links if not re.match(r"\w+:", a or b)}
    expect("relative links exist", {x for x in links if not (w.path.parent / unquote(x)).exists()})
    source, pattern = w.settings.get("requirements", ""), w.settings.get("requirement_id", "")
    if source not in EMPTY:
        try:
            listed = {m[0] for m in re.finditer(pattern, (w.path.parent / source).read_text(encoding="utf-8"))}
        except (OSError, re.error) as e:
            raise WbsError(f"requirements: {e}") from None
        expect("the requirements document lists requirement IDs", [] if listed else [f"no match for {pattern}"])
        expect("every requirement is in a task or excluded in writing", listed - {m[0] for m in re.finditer(pattern, w.text)})
    page = w.path.with_suffix(".html")
    if page.exists():
        old = f'content="{source_hash(w)}"' not in page.read_text(encoding="utf-8")
        expect("the HTML was made from this document", ["run html"] if old else [])

    count = sum(t.approval for t in w.tasks.values())
    print(f"{len(keys)} tasks, {count} approvals, finish {max(w.end.values(), default='not scheduled')}")
    shared = [k for k, t in w.tasks.items() if not t.features]
    if shared:
        print("Not in the feature table:", ", ".join(shared))
    return 1 if failed else 0


def make_html(w, args):
    errors = w.structure_errors() + [f"{k}: not in the schedule" for k in w.tasks if k not in w.begin]
    errors += [f"{k}: scheduled but not a task" for k in w.begin if k not in w.tasks]
    errors += [f"{k}: scheduled more than once" for k in w.twice]
    if errors:
        raise WbsError("\n".join(errors))
    states = issue_states(w) if args.issues else {}
    e, label, repo = html.escape, LABELS[w.lang], w.repo
    stage = {s: i for i, (s, _) in enumerate(w.stages)}

    def plain(text):
        return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text).replace("**", "").replace("`", "")

    def dates(k):
        a, b = w.begin[k], w.end[k]
        return f"{a.month}/{a.day}" + ("" if a == b else f"~{b.month}/{b.day}" if (b - a).days < 365 else f"~{b}")

    def card(k, button):
        t = w.tasks[k]
        state = states.get(k)
        name = f"<b>{k}</b> {e(t.name)}"
        body = (f"<s>{name}</s>" if state == "done" else name) + (f" <i>{label['approval']}</i>" if t.approval else "")
        if state in ("done", "dropped"):
            body += f' <em>{label[state]}</em>'
        if not button or w.begin[k] != w.end[k]:
            body += f"<small>{dates(k)}</small>"
        title = e(f"{plain(t.result)} / {label['first']}: {', '.join(t.deps) or '-'}")
        body = f'<button type="button" title="{title}">{body}</button>' if button else f'<span title="{title}">{body}</span>'
        url = t.issue if t.issue.startswith("https://") else f"https://github.com/{repo}/issues/{t.issue[1:]}"
        if t.issue:
            number = re.search(r"(\d+)/?$", t.issue)
            body += f'<a href="{e(url)}" target="_blank" rel="noopener">{"#" + number[1] if number else "Issue"}</a>'
        data = f' data-id="{k}" data-d="{" ".join(t.deps)}"' if button else ""
        return f'<div class="c s{stage[t.stage] % 8} {state or ""}"{data}>{body}</div>'

    def head(names):
        return "<tr>" + "".join(f"<th>{e(n)}</th>" for n in names) + "</tr>"

    names, column = [s for s, _ in w.stages], label["columns"]
    days = head([column[0], *names, column[3]])
    for r in w.rows("schedule", 4):
        starts = [x.split("(")[0].strip() for x in r[1].split(",")] if r[1] not in EMPTY else []
        going = f"<small>{column[2]}: {e(r[2])}</small>" if r[2] not in EMPTY else ""
        days += f"<tr><th>{e(r[0])}{going}</th>"
        for s in names:
            days += "<td>" + "".join(card(k, True) for k in starts if w.tasks[k].stage == s) + "</td>"
        approve = "<br>".join(f"<b>{k}</b> {e(w.tasks[k].name)}" for k in ids(r[3], "schedule") if k in w.tasks)
        days += f"<td>{approve}</td></tr>"
    features = head([label["feature"], *names])
    for f in dict.fromkeys(f for t in w.tasks.values() for f in t.features):
        features += f"<tr><th>{e(f)}</th>"
        for s in names:
            here = sorted((k for k, t in w.tasks.items() if f in t.features and t.stage == s), key=w.begin.get)
            features += "<td>" + ("".join(card(k, False) for k in here) or label["none"]) + "</td>"
        features += "</tr>"
    cases = "".join(f"<tr><td>{e(c[0])}</td><td>{e(c[2])}</td></tr>" for c in w.cases)
    goal = w.settings.get("goal", "")
    values = dict(
        LANG=w.lang, HASH=source_hash(w), TITLE=e(w.settings["title"]),
        GOAL=f"<p>{label['goal']}: <b>{e(plain(goal))}</b></p>" if goal not in EMPTY else "",
        CASES=f'<div class="w"><table id="k">{head([label["case"], label["finish"]])}{cases}</table></div>' if cases else "",
        STATES=f'<p class="m">{label["states"].format(dt.datetime.now().strftime("%Y-%m-%d %H:%M"))}</p>' if args.issues else "",
        H_STAGES=label["stages"], H_SCHEDULE=label["schedule"], H_FEATURES=label["features"], ARROWS=label["arrows"],
        STAGES="".join(f'<li class="s{i % 8}"><b>{i + 1}. {e(s)}</b>{e(plain(c))}</li>' for i, (s, c) in enumerate(w.stages)),
        WIDTH=str(140 * (len(names) + 2)), SCHEDULE=days, FEATURES=features,
    )
    page = (Path(__file__).resolve().parent / "template.html").read_text(encoding="utf-8")
    page = re.sub(r"@@(\w+)@@", lambda m: values[m[1]], page)
    out = Path(args.out) if args.out else w.path.with_suffix(".html")
    save(out, page)
    print(f"{out}: {len(w.tasks)} tasks" + ("" if args.issues else ", without issue states"))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check, schedule, and render a WBS document.")
    sub = parser.add_subparsers(dest="command", required=True)
    commands = {}
    for name, about in (("check", "check the document"), ("plan", "compute the schedule"), ("html", "render the HTML")):
        commands[name] = sub.add_parser(name, help=about)
        commands[name].add_argument("doc")
    for name in ("plan", "html"):
        commands[name].add_argument("--issues", action="store_true", help="read issue states with gh")
    p = commands["plan"]
    p.add_argument("--from", dest="start", type=dt.date.fromisoformat, help="first day to schedule (default: start)")
    p.add_argument("--done", default="", help="finished tasks, such as R1,P1")
    p.add_argument("--started", default="", help="tasks under way, such as B7,A1=2027-01-05; without a date they keep their start day in the schedule")
    p.add_argument("--tries", type=int, default=1500, help="orders to try")
    p.add_argument("--write", action="store_true", help="write the schedule into the document")
    commands["html"].add_argument("--out", help="default: next to the document")
    args = parser.parse_args(argv)
    if args.command == "plan" and args.tries < 1:
        parser.error("--tries must be 1 or more")
    try:
        return {"check": check, "plan": plan, "html": make_html}[args.command](Wbs(args.doc), args)
    except (WbsError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
