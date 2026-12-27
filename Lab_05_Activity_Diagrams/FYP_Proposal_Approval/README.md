# FYP proposal evaluation and approval

**SEC-532 · Software Design & Architecture**  
Khawaja Absar Ali · 2025-SE-31

[View the one-page PDF](FYP.pdf) · [Edit in diagrams.net](FYP.drawio) · [Open the full-size diagram](FYP.svg)

The activity starts when a student group submits a proposal. It ends either when the group receives an out-of-scope decline or when the system registers the project and notifies both parties.

![Six swimlanes tracing submission, screening, parallel reports, revision, supervisor selection and committee approval](FYP.svg)

## Answers to the five review questions

### 1. What can run simultaneously?

After screening, the technical evaluator assesses feasibility while the research evaluator assesses the literature, research gap and ethics. The fork starts both reviews. The join waits for **two reports from the same round**, even if the first report requests major revision.

### 2. Which outcomes exclude each other?

A submission is complete or incomplete. Screening ends in decline, title revision or progression to evaluation. The system applies the following table after both reports arrive.

| Technical review | Research accepts | Research requests minor revision | Research requests major revision |
|---|---|---|---|
| Accept | Proceed | Minor revision | Major revision |
| Minor revision | Minor revision | Minor revision | Major revision |
| Major revision | Major revision | Major revision | Major revision |

The coordinator uses the preferred supervisor only when available and below the workload limit. Otherwise the coordinator chooses an eligible alternative. The proposed supervisor accepts or declines. The committee approves or requests changes.

### 3. Where does work resume after a correction?

| Trigger | Return point | Exit condition |
|---|---|---|
| Missing information or documents | Record and check the corrected submission | All requirements present |
| Possible title duplication | Screen the new submission again | In scope and distinct, or declined for being outside scope |
| Minor or major revision | Students address combined feedback and resubmit to both reviewers | Both accept |
| Supervisor declines | Choose another eligible faculty member and repeat the offer | A supervisor accepts |
| Committee requests changes | Students revise and return to the relevant review | Committee approves |

**Modeling assumptions.** Each substantive revision starts a fresh pair of evaluations so that the join never waits for a skipped reviewer. A committee request limited to administrative corrections goes directly back to the committee after resubmission. If the committee requests a substantive change, both evaluators review it again and the accepted supervisor remains assigned. The handout gives no failure path for an exhausted faculty list, so the model assumes another eligible candidate can be found.

### 4. Who makes the decisions?

The system checks completeness, combines reports, applies the recommendation rules and routes revisions according to the committee's request. The coordinator judges scope, title distinctness and supervisor eligibility. Each evaluator makes an independent recommendation. The supervisor decides whether to take the project. The committee makes the final approval decision.

### 5. When can registration succeed?

The submission must be complete, in scope and distinct. Both current reports must recommend acceptance, all requested revisions must be addressed, and a supervisor must have accepted. Once the committee verifies these conditions and approves, the system assigns the official FYP ID, registers the project, updates the departmental record and notifies the student group and supervisor.

## Rebuild the diagram

Open the downloaded drawio file in diagrams.net for visual editing. To regenerate the SVG and drawio files from source, run the following commands in this directory with Python 3 and Inkscape installed.

```sh
python build.py
inkscape FYP.svg --export-filename=FYP.pdf
```

The script checks the start and final nodes, decision guards, merge inputs and parallel branch counts. Regeneration overwrites manual edits to the exported files.
