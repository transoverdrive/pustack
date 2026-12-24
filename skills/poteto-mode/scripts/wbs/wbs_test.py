"""End-to-end tests. Run with: python3 -B wbs_test.py"""

import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import wbs

TEMPLATE = Path(__file__).resolve().parents[4] / "templates/planning/wbs.md"


class WbsTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)
        self.doc = self.dir / "wbs.md"
        self.page = self.dir / "wbs.html"

    def write(self, *tasks, approvals=3, sessions=4, lane_b="2 | 1", **settings):
        """Writes the template with these tasks: (id, prerequisites, days, approver, issue)."""
        values = dict(title="T", lang="ko", start="2027-01-04", approvals_per_day=approvals, sessions=sessions, days_off="sat, sun", **settings)
        rows = [(*t, *[""] * (5 - len(t))) for t in tasks]
        tables = dict(
            settings=[f"| {k} | {v} |" for k, v in values.items()],
            lanes=["| A | x | x | 2 | 1 |", f"| B | x | x | {lane_b} |", "| D | x | x | 2 | 1 |"],
            tasks=[f"| {i} | n{i} | s | f | r | {deps} | {days}일 | {who} | {issue} |" for i, deps, days, who, issue in rows],
            stages=["| s | c |"], schedule=[], cases=["| base |  |  |", f"| late | {tasks[-1][0]}+1 |  |"],
        )
        out, name, skip = [], None, 0
        for line in TEMPLATE.read_text(encoding="utf-8").split("\n"):
            mark = wbs.MARK.fullmatch(line.strip())
            if mark:
                name, skip = mark[1], 0
            elif name and line.startswith("|"):
                skip += 1
                if skip > 2:
                    continue
                if skip == 2:
                    out += [line, *tables[name]]
                    continue
            out.append(line)
        self.doc.write_text("\n".join(out), encoding="utf-8")

    def run_wbs(self, command, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = wbs.main([command, str(self.doc), *args])
        return code, out.getvalue()

    def ok(self, command, *args):
        code, out = self.run_wbs(command, *args)
        self.assertEqual(code, 0, out)

    def plan(self, *args):
        self.ok("plan", "--tries", "20", "--write", *args)
        if not self.page.exists():
            self.ok("check")

    def fails(self, text, command="check", *args):
        code, out = self.run_wbs(command, *args)
        self.assertNotEqual(code, 0, out)
        self.assertIn(text, out)

    def edit(self, old, new):
        text = self.doc.read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, old)
        self.doc.write_text(text.replace(old, new), encoding="utf-8")

    def dates(self, task):
        w = wbs.Wbs(self.doc)
        return f"{w.begin[task]:%m-%d}~{w.end[task]:%m-%d}"

    def move(self, task, first, last):
        """Hand-edits one task's dates in the schedule table."""
        w = wbs.Wbs(self.doc)
        w.begin[task], w.end[task] = wbs.iso_date(first, ""), wbs.iso_date(last, "")
        wbs.write_tables(w, [("schedule", wbs.schedule_table(w, w.begin, w.end), wbs.schedule_mark(w, w.planned, w.afternoon))])

    def test_new_document_from_template_to_html(self):
        self.doc.write_text(TEMPLATE.read_text(encoding="utf-8") + "\nmy note | stays\n", encoding="utf-8")
        before = self.doc.read_text(encoding="utf-8")
        self.ok("plan", "--tries", "5")
        self.assertEqual(self.doc.read_text(encoding="utf-8"), before)
        self.plan()
        written = self.doc.read_text(encoding="utf-8")
        self.plan()
        self.assertEqual(self.doc.read_text(encoding="utf-8"), written)
        kept = [x for x in before.split("\n") if not x.startswith("|") and "wbs:schedule" not in x]
        self.assertEqual([x for x in written.split("\n") if not x.startswith("|") and "wbs:schedule" not in x], kept)
        self.ok("html")
        self.ok("check")

    def test_schedule_respects_order_limits_and_days_off(self):
        self.write(("D1", "", 1, "user"), ("D2", "", 1, "user"), ("B1", "D1", 2), ("A1", "D1", 2), ("A2", "B1, A1", 1), approvals=1, sessions=1)
        self.plan()
        w = wbs.Wbs(self.doc)
        self.assertNotEqual(w.end["D1"], w.end["D2"])
        self.assertTrue(all(w.works(d) for d in [*w.begin.values(), *w.end.values()]))
        self.assertEqual(w.end["A2"], w.workday(w.start, 6))  # seven days of work, one session
        self.assertEqual([c[2] for c in w.cases], [str(w.workday(w.start, n)) for n in (6, 7)])
        self.write(("A1", "", 270))
        self.plan()
        self.assertEqual(str(wbs.Wbs(self.doc).end["A1"]), "2028-01-14")  # more than a year later

    def test_replan_midway(self):
        self.write(("D1", "", 1.5), ("A1", "D1", 2), ("B1", "A1", 1))
        self.plan()
        self.assertEqual((self.dates("D1"), self.dates("A1")), ("01-04~01-05", "01-05~01-07"))
        self.fails("--from", "plan", "--done", "D1", "--write")
        self.plan("--from", "2027-01-06", "--done", "D1", "--started", "A1")
        self.assertEqual((self.dates("D1"), self.dates("A1")), ("01-04~01-05", "01-05~01-07"))
        self.edit("| D1 | 2일 |", "| D1 | 3일 |")
        self.plan()  # remembers what is done, and that A1 began in the afternoon
        self.assertEqual((self.dates("D1"), self.dates("A1")), ("01-04~01-05", "01-05~01-08"))
        self.fails("--from", "plan", "--done", "A1", "--write")
        self.fails("A1: 3.5 days are used up", "plan", "--from", "2027-01-11")

        # A task that began on another day than planned counts from that day.
        self.write(("D1", "", 1), ("A1", "D1", 5), ("B1", "A1", 1))
        self.plan()
        replan = "--from", "2027-01-08", "--done", "D1", "--started"
        self.plan(*replan, "A1=2027-01-07")
        self.assertEqual((self.dates("A1"), self.dates("B1")), ("01-07~01-13", "01-14~01-14"))
        self.plan("--from", "2027-01-11")  # remembers the actual start day
        self.assertEqual(self.dates("A1"), "01-07~01-13")
        self.fails("the start day must be before 2027-01-11", "plan", "--from", "2027-01-11", "--started", "A1=2027-01-11")

        # Work that only waits for approval takes no session from the rest.
        self.write(("D1", "", 1, "user"), ("B1", "", 1, "user"), ("B2", "", 1), ("A1", "", 1), approvals=1, sessions=2, first="D1, B1")
        self.plan()
        self.plan("--from", "2027-01-05", "--done", "D1", "--started", "B1")
        self.assertEqual({self.dates(k)[-5:] for k in ("B1", "B2", "A1")}, {"01-05"})

    def test_check_catches_an_outdated_or_impossible_schedule(self):
        tasks = ("D1", "", 1, "user"), ("B1", "D1", 2), ("B2", "D1", 2), ("A1", "B1", 1)
        self.write(*tasks)
        self.plan()
        self.edit("| B1 | 1일 |", "| B1 | 3일 |")
        self.fails("scheduled days match durations: A1")
        self.fails("run plan --write")
        self.write(*tasks)
        self.plan()
        self.edit("| start | 2027-01-04 |", "| start | 2027-01-11 |")
        self.fails("run plan --write")
        self.plan()
        self.assertEqual(self.dates("D1"), "01-11~01-11")  # nothing was done yet, so all of it moves
        for day in ("2027-01-13", "2027-01-11"):  # the full day B1 ends on, and before B1
            self.move("A1", day, day)
            self.fails("A1 starts before B1 ends")
        self.write(*tasks, lane_b="1 | 1")
        self.plan()
        self.move("B1", "2027-01-18", "2027-01-20")
        self.move("B2", "2027-01-18", "2027-01-20")
        self.fails("lane B on 2027-01-19")
        # Three half days do not fit in one day, whether in a chain or side by side.
        self.write(("A1", "", 0.5), ("A2", "A1", 0.5), ("A3", "A2", 0.5))
        self.plan()
        self.move("A3", "2027-01-04", "2027-01-04")
        self.fails("A3 starts before A2 ends")
        self.write(("B1", "", 0.5), ("B2", "", 0.5), ("B3", "", 0.5), sessions=3, lane_b="3 | 2")
        self.plan()
        self.move("B3", "2027-01-04", "2027-01-04")
        self.fails("sessions on 2027-01-04")

    def test_mistakes_stop_with_a_reason(self):
        good = "D1", "", 1
        for row, text in [
            (("B1", "D9", 1), "B1: unknown prerequisite D9"),
            (("B1", "B1", 1), "cycle among: B1"),
            (("B1", "D1과", 1), "B1: not a task ID"),
            (("B1", "D1", "약 2"), "B1: cannot read duration"),
            (("B1", "D1", 1, "없음"), "B1: leave approval empty"),
            (("B1", "D1", 1, "", "#12"), "B1: #12 needs 'repo'"),
            (("C1", "D1", 1), "C1: no lane C"),
        ]:
            with self.subTest(text):
                self.write(good, row)
                self.fails(text)
        (self.dir / "prd.md").write_text("REQ-1 REQ-2", encoding="utf-8")
        self.write(good, requirements="prd.md", requirement_id=r"REQ-\d")
        self.edit("| r |", "| REQ-1 [x](none.md) |")
        self.fails("excluded in writing: REQ-2")
        self.fails("relative links exist: none.md")

    def test_issue_states_in_plan_and_html(self):
        self.write(("D1", "", 1, "", "#11"), ("B1", "D1", 1, "", "#12"), repo="o/n")
        self.edit("| nB1 |", '| <img src=x onerror="alert(1)"> |')
        self.plan()

        def gh(*reasons):
            rows = [dict(number=11 + i, state="CLOSED" if r else "OPEN", stateReason=r) for i, r in enumerate(reasons)]
            return mock.patch.object(wbs.subprocess, "run", return_value=mock.Mock(returncode=0, stdout=json.dumps(rows)))

        with gh("COMPLETED", ""):
            self.plan("--from", "2027-01-07", "--issues")
            self.assertEqual((self.dates("D1"), self.dates("B1")), ("01-04~01-04", "01-07~01-07"))
            self.ok("html", "--issues")
        page = self.page.read_text(encoding="utf-8")
        self.assertIn('done" data-id="D1"', page)
        self.assertIn('href="https://github.com/o/n/issues/12"', page)
        self.assertNotIn("<img", page)
        self.assertNotIn("@@", page)
        reopen = "plan", "--from", "2027-01-08", "--issues"
        with gh("", ""):
            self.fails("D1: finished in the schedule, but its issue is open", *reopen)
            self.ok(*reopen, "--done", "D1")
            self.fails("--from", "plan", "--started", "D1")
            self.fails("D1: 4 days are used up", *reopen, "--started", "D1")
        with gh("COMPLETED", "NOT_PLANNED"):
            self.fails("closed as not planned", "plan", "--issues")
        with mock.patch.object(wbs.subprocess, "run", side_effect=FileNotFoundError):
            self.fails("gh is not installed", "html", "--issues")
        self.assertEqual(self.page.read_text(encoding="utf-8"), page)
        self.edit("| T |", "| T2 |")
        self.fails("run html")


if __name__ == "__main__":
    unittest.main()
