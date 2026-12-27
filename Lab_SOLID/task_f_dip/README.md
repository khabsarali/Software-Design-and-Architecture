# Task F — Dependency inversion

[service.py](service.py) receives FeePolicy, PaymentMethod, RegistrationRepository and Notifier through its dataclass constructor. Python protocols let each collaborator supply the required operation without inheriting implementation code.

The [driver](../main.py) constructs three services sharing one repository. It switches from card and email to cash and console, then to wallet and console. The service only calculates, requests payment, saves and confirms. A failed payment stops the workflow before storage.
