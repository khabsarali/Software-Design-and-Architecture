# Task B — Single responsibility

[registration.py](registration.py) separates three reasons to change. Registration holds a student, event and seat count. FeeCalculator applies the category rule. InMemoryRepository stores each complete record and prints a simulated save.

For two seats the base fee is 2 × PKR 1,000. A student saves PKR 400 and pays PKR 1,600. A regular registration costs PKR 2,000.

The [service](../task_f_dip/service.py) coordinates these objects. Run the [lab tests](../task_g_tests/) to check both totals and the stored fields.
