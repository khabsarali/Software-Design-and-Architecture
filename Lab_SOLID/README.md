# Campus event registration with SOLID

**Khawaja Absar Ali · 2025-SE-31 · SEC-532**  
Software Design & Architecture · University of Azad Jammu and Kashmir

This lab refactors a single registration manager into a workflow that can use different payment and confirmation methods. Payments and messages are simulated. Registrations stay in memory for one run.

## Run the lab

From this directory, use Python 3.9 or newer. No packages are required.

```sh
python task_a_diagnosis/starter.py
python main.py
python -m unittest discover -s task_g_tests -v
```

## Submission guide

| Task | Implementation and explanation |
|---|---|
| [A · Diagnosis](task_a_diagnosis/) | Starter, original output and design note covering all five violations |
| [B · Single responsibility](task_b_srp/) | Record, fee calculation and storage |
| [C · Open/closed](task_c_ocp/) | Card, cash and wallet payments |
| [D · Liskov substitution](task_d_lsp/) | Shared ticket pricing and explicit refund capability |
| [E · Interface segregation](task_e_isp/) | Email and console channels |
| [F · Dependency inversion](task_f_dip/) | Service with injected collaborators |
| [G · Integration and tests](task_g_tests/) | Scenarios, automated checks and console evidence |

[Design note](task_a_diagnosis/README.md) · [Class diagram](diagram.md) · [Driver](main.py) · [Demo output](task_g_tests/demo.txt) · [Test results](task_g_tests/results.txt)
