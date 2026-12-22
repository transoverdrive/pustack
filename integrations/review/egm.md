# EGM review guide

Selection follows `references/common/review.md` "When to review." interrogate and testing own reproducible code defects; ux-mode and specialist owners own UX judgments.

## Choosing personas and standards

Target only the scope that needs further review under review "Reuse and reopen."

Pick the rows that match the review purpose. For several purposes, pick each matching row. Read only the selected personas and standards and the required source material. Record requested perspectives separately from the actual number of reviewers.

For each review unit, decide one persona, a standard or none, and the target files and sections, and pass them to a fresh reviewer.

Read persona files from `vendor/egm/agents/` and standard files from `vendor/egm/resources/document_standards/`.

| Review purpose | Persona file | Standard file |
|---|---|---|
| Overall direction, simplicity, overdesign | `zoom_out.md` | `zoom-out-standard.md` |
| Contradictions, tradeoffs, and alternatives in a design | `inventive_catalyst.md` | None — use the persona's internal patterns |
| Whether the document is understandable on its own | `comprehension.md` | None |
| Design of a feature spec | `design_critic.md` | `feature-spec-standard.md` |
| Structure of a feature spec | `structural.md` | `feature-spec-standard.md` |
| Feasibility of a detailed implementation plan | `implementation_readiness.md` | `implementation-readiness-standard.md` |
| Consistency of a detailed implementation plan with current code | `codebase_details.md` | `implementation-readiness-standard.md` |
| Style and concision — no separate standard specified | `style.md` | None |
| Style, with the feature-spec standard explicitly specified | `style.md` | `feature-spec-standard.md` |
| Value, risk, and cost of a proposal | No fixed persona | `heilmeier-standard.md` |
| Whether a document can reproduce current behavior | No fixed persona | `re-implementation-standard.md` |

"None" means no standard file is read. "No fixed persona" runs after the caller specifies a persona. Do not guess combinations.

Have comprehension read only the target document and required instructions first. Do not give it code or the author's explanation. Comparison with code is a separate review. Do not apply the re-implementation standard to comprehension.

Return product and policy choices to their decision owners, requirement and classification changes to requirements, technical defects to architect, plan defects to multi-phase-plan, and implementation defects to the work owner.

**Use lite questions only.** From `vendor/egm/skills/egm-lite/SKILL.md` `4. ADVERSARIAL DIFF REVIEW` → `B. The Diff Review Rubric`, pick only numbered questions 1–5 to fit the purpose, including the replacement questions for changes to documents or specs only. Do not bring in the LGTM binary judgment or the automatic exclusion of earlier CONTESTs in that section's lead-in, or lite's other execution, output, and disposition rules. Do not require a new checklist file.

## One round

1. Check the target, scope, authority, the actual current source text, and the C3 state. If any of these cannot be identified, return that scope as `BLOCKED`.
2. Read the selected files and required source material. When URLs cannot be opened, provide approved local source material. When required inputs are missing, return under review "Status vocabulary." The brief carries the selected persona and standard (or the fact that none is used), `Mode: REVIEW`, the actual vendor paths, the adjustments below that apply, and review's source contracts for inputs, questions, results, states, dispositions, C3, and read-only (including what is not given).
   Resolve vendor relative links from the files that contain them, and map EGM-root paths and `${CLAUDE_PLUGIN_ROOT}` to the current package's `vendor/egm/`.
3. Before calling, check model-selection and the current harness's delegation schema, settings, and permissions. Call a registered persona by the `name` in its file; when it is not registered, use an ordinary fresh reviewer. The fresh reviewer reads the selected persona file and applies it as role instructions. When a standard was selected, it reads that too and applies it as evaluation criteria. When no actual synthesis is needed, delegate in one level.
4. Wait for the actual final results. Collect completion or `NOT RUN` and unread material per perspective, and pass them to review "Return results" and "Status vocabulary." Repairs, rechecks, and fresh reviewers for affected scope follow review "Finding dispositions" and "Repetition and stopping (C3)" within the same C3.

## Adjustments to give reviewers

Pass only the rows below that apply to the selected persona and actual target.

| Applies to | Execution rule to pass on |
|---|---|
| implementation_readiness | Flag open decisions about observable contracts, APIs, owners, errors, numeric meaning, and transitions. Choosing helpers, fixtures, or names within approval is not itself a defect |
| Contracts, policies, tests | Static contradictions with or between canonical sources are evidence too. Keep the product's required tests and independent expectations |
| Language, format, authority | Follow the project's language, current templates, the same canonical source, and approved scope. Do not make edits, commits, pushes, or external writes without authority |
| Alternatives, inventive, cost | Do not force prototypes, arena, or inventive transformations on small, settled work. Leave unobserved cost and scale figures unconfirmed |
| Delegation and scope of explicitly requested documentation | Do not trigger delegation or approval automatically from directory or file counts. Do not read removal of count criteria as unlimited delegation or expansion |

## Results

Common result fields and states follow review "Return results" and "Status vocabulary." This file sets out only the EGM additions; preserve them as follows.

- Blocker and Major are mandatory, Nit is nonblocking, and inventive_catalyst recommendations are nonblocking regardless of rating. Main does not re-rate the original severity; disagreements go through CONTEST or ESCALATE.
- comprehension returns a 2–5 sentence paraphrase under each of the two headings `What this proposes` and `How the existing system works, per this document`, and these are kept through synthesis.

## Do not

- Run the upstream brainstorm → draft → review orchestration or its own loops.
- Multiply reviewers or rounds by the number of personas or standards.
- Create a new SDK, fixed JSON inputs, or mandatory report filenames.
- Create `.agents/` or `.claude/` directories inside `vendor/egm/`.
