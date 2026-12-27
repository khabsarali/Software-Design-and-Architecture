# Lab 04 · ATM cash withdrawal

**Khawaja Absar Ali · 2025-SE-31 · SEC-532 · Semester 3**

[View the sequence diagram](SDA_W04_2025-SE-31.pdf) · [Editable draw.io source](SDA_W04_2025-SE-31.drawio)

Open the downloaded `.drawio` file in [diagrams.net](https://app.diagrams.net/) using **File → Open From → Device**. Read from top to bottom. At each `alt` frame, follow only the branch whose condition is true.

### Lecture 04 · Task 04

[Trace three withdrawal outcomes](Lecture_Walkthrough/) using the lecture’s PKR 2,000 example. The assessed diagram above uses PKR 5,000 and shows the balance check and debit as separate messages.

## Design note

The customer inserts a card and enters a PIN. The ATM sends both the card details and the PIN to BankSystem for validation. The outer alternative separates valid and invalid PINs. A rejected PIN ends the interaction with an error message. Only after acceptance can the customer request PKR 5,000. BankSystem asks Account whether the available balance covers the withdrawal. The inner alternative separates the two possible replies. With sufficient funds, BankSystem waits for Account to confirm the debit before approving the withdrawal. The ATM then dispenses cash and displays a success message. With insufficient funds, the ATM displays the refusal without debiting the account or dispensing cash. We assume the network is available and the ATM holds enough cash.

## Six design questions

| Question | Answer |
|---|---|
| Who starts the interaction? | Customer sends **Insert card** to ATM. |
| Who validates the PIN? | BankSystem checks the PIN against the card details. |
| Who knows the available funds? | Account compares the available balance with PKR 5,000. An exact match qualifies. |
| Which message permits cash dispensing? | **Withdrawal approved** from BankSystem to ATM, after **Debit confirmed** from Account. |
| How does the ATM handle insufficient funds? | It displays “Insufficient funds” after BankSystem declines. No debit or payout occurs. |
| What changes for a wrong PIN? | The outer `[invalid PIN]` branch skips the withdrawal request and the entire balance check. The ATM displays “Invalid PIN”. |

## Scenario checks

| PIN | Available balance | Expected outcome | Requirements |
|---|---:|---|---|
| Valid | PKR 5,000 | Debit PKR 5,000, confirm, approve, dispense PKR 5,000 and display success | FR-01–07 |
| Valid | PKR 4,999 | Decline and display insufficient funds. Balance stays unchanged. | FR-01–05, FR-08 |
| Invalid | Never queried | Reject PIN and display error. No withdrawal request reaches the bank. | FR-01–02, FR-09 |
