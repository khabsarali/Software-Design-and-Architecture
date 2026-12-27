# Task E — Interface segregation

[notifications.py](notifications.py) gives the workflow a single operation, `send(message)`. EmailNotifier prints an EMAIL prefix and ConsoleNotifier prints a CONSOLE prefix. Neither implementation needs an SMS method or an unsupported channel stub.

Compare the first and second confirmations in the [demo output](../task_g_tests/demo.txt). Both use the same confirmation text.
