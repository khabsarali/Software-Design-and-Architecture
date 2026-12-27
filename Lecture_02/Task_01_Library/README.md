# Group activity · Library lending

Lecture 02, slides 25–26 · Option A

## 1. Finding conceptual classes

**Noun phrases.** A **member** with an active **membership** reserves a **book**. A librarian scans a **copy** to start a **loan**. A late return may incur a **fine**. The verb “reserves” also implies a **reservation** that persists until collection or cancellation.

**Category check.** Reviewing transactions reveals a payment that the first description missed. A librarian is an actor here. We do not need staff records to track borrowing.

| Category | Candidate | Reason |
|---|---|---|
| Person | Member | Identifies the borrower even when two people share a name. |
| Agreement | Membership | Determines the dates on which borrowing is allowed. |
| Description | Book | Stores the title and edition shared by physical copies. |
| Physical item | BookCopy | Carries a unique barcode and its own lending status. |
| Transaction | Loan | Connects a member to a copy for a specific period. |
| Request | Reservation | Holds a member’s place in the queue for a book. |
| Charge | Fine | Records the amount owed for a late return. |
| Transaction | Payment | Records when and how much a member paid toward a fine. |

## 2. Three design classes

| Class | State | Behavior |
|---|---|---|
| Membership | memberId, startDay, endDay | isActive(day), holder() |
| BookCopy | barcode, bookId, onLoan | isAvailable(), checkOut(), checkIn() |
| Loan | memberId, copy, dueDay, returnedDay | returnOn(day), overdueDays(day) |

## 3. Abstraction

I separated a book from its copies because one copy can be on loan while another stays available. I kept the due day on the loan because the same copy can have different deadlines over time. A reservation targets a title so any matching copy can satisfy it. I left out shelf colour and supplier details because neither affects checkout or returns.

## 4. Invented software object

A **CheckoutController** checks membership and starts a loan only when the copy is available. For example, if member M2 requests copy C1 while M1 holds it, the controller rejects the request and leaves M1’s loan intact.

## Run the example

From this directory, run the following commands with a C++17 compiler.

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o demo
./demo
```

The demo uses integer days and a 14-day loan. It checks expired membership, double checkout, independent copies, late return and reuse. A successful run prints `Library checks passed`. Reservations and payments stay in the conceptual model.
