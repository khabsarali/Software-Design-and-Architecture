# Coupling quick check

| Case | Classification | Why it matters | Design choice |
|---|---|---|---|
| A · Required student ID | Data | The receiver needs exactly the supplied identifier. | Keep the single argument. |
| B · Whole student for a name | Stamp | The report depends on the student record layout and sees unrelated fields. | Pass the display name. |
| C · PDF mode | Control | The caller selects an internal branch. New modes expand the decision and its tests. | Expose a PDF export operation or inject a renderer. |
| D · Shared registration count | Common | Both writers can change the same global counter. Concurrent updates may be lost. | Let one registration service own updates and expose a count query. |

Two other dependencies complete the lecture spectrum. Registration and Finance have **external coupling** when both parse the same payment CSV format. A shared adapter can isolate column changes. **Content coupling** occurs when Registration writes Finance’s private balance directly. A public payment operation lets Finance enforce its own rules. Independent attendance and payroll modules illustrate the uncoupled baseline.

## Fee refactoring

Run `python fees.py` in this directory with Python 3.7 or newer. The before version accepts a student record. The revised version needs only credit hours, so changing a student's name or adding a phone field leaves the calculation untouched. Registration extracts the value at the boundary.

The script checks both versions at 0, 1 and 18 hours. At the lecture rate of PKR 5,000 per hour the expected fees are PKR 0, 5,000 and 90,000.
