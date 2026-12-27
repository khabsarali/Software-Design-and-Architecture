# Why does registration break on opening day?

*PDF page 3 · Opening discussion*

## A. Slow pages and failed requests

The app worked for 300 users. When 8,000 students sign in over ten minutes, the average is about 13 sign-ins per second. The busiest seconds may be much higher, and each student can make several requests. The symptoms suggest a capacity problem somewhere along the shared request path.

I would replay the rush and compare response times with database connection waits, lock waits and time spent calling other services. If every application instance waits for a database connection, adding more instances could increase contention. If the database is idle and application CPUs are saturated, extra instances may help.

## B. One rule breaks three screens

This points to detailed design. Screens may each implement a copy of the rule or rely on the internal format of a shared validator. Trace the three call sites, put the rule in one registration policy and return a stable decision that each screen can display.

**How to defend the distinction.** A regression that one student can reproduce after a rule change deserves a policy test. Failures that only appear under simultaneous demand deserve a load test. Both can occur in the same release.

[See the policy example and its tests](../Task_04_Scaling/)
