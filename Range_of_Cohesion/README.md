# Range of Cohesion

Khawaja Absar Ali · 2025-SE-31 · SEC-532

The three exercises below follow *Range of Cohesion.pdf*. The C++ demonstration extends the code review question.

| Slides | Exercise | Result |
| --- | --- | --- |
| 16 | [Classify three scenarios](Task_01_Scenarios/) | Identify what connects the activities in each case. |
| 19–21 | [Review OrderService](Task_02_Order_Service/) | Choose a design, implement it and check the workflow. |
| 22 | [Decide when to split a module](Task_03_Discussion/) | Weigh independent changes against coordination costs. |

## Seven forms, from weakest to strongest

| Form | What holds the module together? | Example |
| --- | --- | --- |
| Coincidental | Convenience alone | A helper file contains a date parser and an image resizer. |
| Logical | A selector chooses among related operations | A format flag selects CSV or XML export. |
| Temporal | A shared event or time | Startup loads settings and registers monitoring. |
| Procedural | A required order of actions | A closing routine locks the door before arming the alarm. |
| Communicational | Operations use the same record | A component calculates and displays an invoice total. |
| Sequential | Each step consumes the previous result | A parser feeds a normalizer, which feeds a validator. |
| Functional | Every step serves one precise goal | A calculator determines sales tax for a purchase. |

Cohesion describes how responsibilities fit inside a module. Coupling describes dependencies across modules. Splitting a module can improve the first while making the second worse.
