# Task G — Integration and verification

Run these commands from the lab directory with Python 3.9 or newer.

```sh
python main.py
python -m unittest discover -s task_g_tests -v
```

| Student | Seats | Category | Payment | Total | Confirmation |
|---|---:|---|---|---:|---|
| Ayesha | 2 | Student | Card | PKR 1,600 | Email |
| Ali | 2 | Regular | Cash | PKR 2,000 | Console |
| Sara | 1 | Student | Wallet | PKR 800 | Console |

The [driver](../main.py) saves three records, prints both ticket prices and processes one refund. The [tests](test_registration.py) check the output order, fee rules, stored fields, declined payment, ticket capabilities, notifier interfaces and zero-seat rejection.

[Original output](../task_a_diagnosis/output.txt) · [Refactored output](demo.txt) · [Test run](results.txt)
