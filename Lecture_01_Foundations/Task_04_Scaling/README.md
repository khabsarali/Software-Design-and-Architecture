# From 500 pilot users to 20,000 students

*PDF page 25 · Mini case*

## What would I keep?

Keep one deployable application and a relational database while they meet the measured load. A small team can release changes together, and a single transaction can reserve a seat and record enrollment. Twenty thousand accounts alone tell us little about peak demand.

## What would I modularize?

| Module | Responsibility |
|---|---|
| Identity | Authenticate students and staff |
| Catalog | Publish offerings and prerequisites |
| Registration | Check eligibility, manage seats and record enrollment |
| Billing | Calculate and collect fees |
| Notifications | Deliver confirmations and track retries |

Registration owns the final decision. All screens request enrollment through the same operation. A cached catalog can show an approximate seat count, but Registration must check the current capacity when it writes.

## Which decisions become architectural?

**Context.** Many students may compete for the last seat while an external email provider is slow.

**Decision.** In one database transaction, lock the section row, check availability, insert the enrollment and record a pending confirmation. Enforce a unique student and section pair. A background worker sends committed confirmations using the enrollment ID to deduplicate retries where the provider supports it.

**Alternative and consequences.** Sending email during registration is simpler to implement but keeps students waiting and can extend lock times. The worker isolates outages at the cost of delayed delivery, retry handling and monitoring. A popular section may still serialize many requests.

## Which qualities matter more?

Prioritize correctness, peak throughput, response time and availability. Race two requests for one seat and verify exactly one succeeds. Replay the registration rush and measure the 95th percentile response time and error rate. Disconnect email delivery, restore it and check that pending confirmations drain without losing enrollments.

## Optional C++17 demonstration

[main.cpp](main.cpp) models a single section in memory. The section hides its roster and delegates rule ordering to a policy. The example assumes duplicate checks come first, followed by prerequisites and capacity. It runs sequentially and does not implement the database or email worker.

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o registration
./registration
```

On Windows PowerShell, run ` .\registration.exe` after compiling. Expect five PASS lines and exit code 0.
