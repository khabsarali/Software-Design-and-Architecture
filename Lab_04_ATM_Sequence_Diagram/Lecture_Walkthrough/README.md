# Task 04 · ATM withdrawal

[Lab 04 submission](../) · **Lecture 04, slide 17.** Place the four participants across the top. Draw their lifelines vertically and read messages from top to bottom as time advances. Each horizontal arrow connects a sender and receiver.

## Withdrawal sequence

Assume a valid card, a positive amount supported by the ATM and a working dispenser with enough cash. The bank validates the PIN. The account checks funds and debits in one operation. The amounts below are illustrative.

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant ATM
    participant BankSystem
    participant Account
    Customer->>ATM: Insert card and enter PIN
    ATM->>BankSystem: Validate card and PIN
    BankSystem-->>ATM: Authentication result
    alt Invalid PIN
        ATM-->>Customer: Show authentication failure
    else Valid PIN
        ATM-->>Customer: Prompt for amount
        Customer->>ATM: Request withdrawal of 2000
        ATM->>BankSystem: Withdraw 2000
        BankSystem->>Account: Debit 2000 if funds permit
        alt Balance at least 2000
            Account-->>BankSystem: Debit successful
            BankSystem-->>ATM: Approved
            ATM-->>Customer: Dispense 2000
        else Insufficient balance
            Account-->>BankSystem: Declined with no debit
            BankSystem-->>ATM: Insufficient funds
            ATM-->>Customer: Display insufficient funds
        end
    end
    ATM-->>Customer: Return card
```

## Trace the alternatives

| PIN | Starting balance | Requested | Cash dispensed | Closing balance |
| --- | ---: | ---: | ---: | ---: |
| Invalid | 3,000 | No prompt | 0 | 3,000 |
| Valid | 1,999 | 2,000 | 0 | 1,999 |
| Valid | 2,000 | 2,000 | 2,000 | 0 |

The exact-balance case succeeds. A failed PIN prevents an account call, while insufficient funds cause the account to decline the debit. Every path returns the card.
