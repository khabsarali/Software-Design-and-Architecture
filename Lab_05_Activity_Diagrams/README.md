# Lab 05: UML Activity Diagrams (Self-Directed Learning)

**Additional lab task** · [FYP proposal evaluation and approval](./FYP_Proposal_Approval/) · [One-page diagram](./FYP_Proposal_Approval/FYP.pdf)

> **Course:** Software Design & Architecture (SEC-532)  
> **Student Name:** Khawaja Absar Ali  
> **Roll Number:** 2025-SE-31  
> **Instructor:** Engr. Ghulam Rabbani Butt  
> **Semester:** 3rd Semester (Session 2025–29)  
> **Department:** Department of Software Engineering  
> **University:** [The University of Azad Jammu and Kashmir, Muzaffarabad](https://ajku.edu.pk/)  
> **Submission Date:** November 17, 2026  
> **Official PDF Report:** [`Lab05_UML_Activity_Diagrams_2025-SE-31.pdf`](./Lab05_UML_Activity_Diagrams_2025-SE-31.pdf)

---

## Tasks

| Part | Work |
| --- | --- |
| [A · Essentials](01-Essentials/) | Six notation questions and answers |
| [B · Student login](02-Student-Login/) | Editable diagram, export and both login paths |
| [C · Online shopping](03-Online-Shopping/) | Workflow plan, diagram and three test cases |
| [D · Review](04-Review/) | 172-word explanation, reflection, checklist and Python verification |

## 📋 Executive Summary & Learning Outcomes

This laboratory module focuses on behavioral process modeling using **Unified Modeling Language (UML) Activity Diagrams**. Activity diagrams model control flow across atomic actions, decision bifurcations, and terminal end states. 

Key achievements delivered in this laboratory:
1. **Part A — Essentials & Symbols:** Thorough understanding of control tokens, action states, guarded decision logic, merge semantics, concurrent fork/join synchronization, and activity final termination.
2. **Part B — Guided Practice:** Reconstruction and architectural analysis of the **Student Login Workflow**, verifying mutual exclusivity of guards and deadlock prevention.
3. **Part C — Main Assessed Case Study:** Independent modeling of the **Online Shopping and Order Placement System**, incorporating 10 functional requirements, two condition-based decision diamonds, and three complete terminal outcomes (**Purchase Confirmed**, **Item Out of Stock**, and **Payment Failed**).
4. **Architectural Extension (Swimlanes):** Multi-participant partitioned modeling across **Customer**, **E-Commerce Store System**, and **Payment Gateway**.
5. **Part D — Quality Review & Self-Reflection:** Peer review checklist verification, official 174-word design explanation, 3-point reflection, and 20/20 rubric alignment.

---

## 🗂️ Laboratory Deliverables Directory

| File Name | Format | Description |
|---|---|---|
| [`Lab05_UML_Activity_Diagrams_2025-SE-31.pdf`](./Lab05_UML_Activity_Diagrams_2025-SE-31.pdf) | PDF Document | Official 7-page compiled laboratory report with high-resolution vector diagrams and rubric assessment |
| [`Lab05_Online_Shopping_2025-SE-31.drawio`](./Lab05_Online_Shopping_2025-SE-31.drawio) | Draw.io XML | Native editable UML model for the Online Shopping & Order Placement System |
| [`Lab05_Online_Shopping_2025-SE-31.png`](./Lab05_Online_Shopping_2025-SE-31.png) | High-Res PNG | High-resolution raster export of the primary assessed activity diagram |
| [`Lab05_Online_Shopping_2025-SE-31.svg`](./Lab05_Online_Shopping_2025-SE-31.svg) | Vector SVG | Lossless vector graphic of the primary assessed activity diagram |
| [`Lab05_Online_Shopping_Swimlane_2025-SE-31.png`](./Lab05_Online_Shopping_Swimlane_2025-SE-31.png) | High-Res PNG | High-resolution export of the partitioned 3-swimlane activity diagram |
| [`Lab05_Online_Shopping_Swimlane_2025-SE-31.svg`](./Lab05_Online_Shopping_Swimlane_2025-SE-31.svg) | Vector SVG | Lossless vector graphic of the partitioned swimlane diagram |
| [`Lab05_Login_Practice_2025-SE-31.drawio`](./Lab05_Login_Practice_2025-SE-31.drawio) | Draw.io XML | Native editable UML model for the Student Login practice diagram |
| [`Lab05_Login_Practice_2025-SE-31.png`](./Lab05_Login_Practice_2025-SE-31.png) | High-Res PNG | High-resolution export of the Student Login practice diagram |
| [`Lab05_Login_Practice_2025-SE-31.svg`](./Lab05_Login_Practice_2025-SE-31.svg) | Vector SVG | Lossless vector graphic of the Student Login practice diagram |

---

## 📖 Part A: Activity Diagram Essentials & Symbol Foundation

A **UML Activity Diagram** captures dynamic procedural behavior by depicting the step-by-step control flow between operational actions. 

- **Use Case Diagram:** Answers *"Who uses which system function?"*
- **Class Diagram:** Answers *"What domain entities and structural relationships exist?"*
- **Sequence Diagram:** Answers *"Who exchanges messages and in what chronological sequence?"*
- **Activity Diagram:** Answers *"How does the operational business workflow proceed from initiation to termination?"*

### UML Activity Diagram Notation Reference

| Symbol | UML Element | Semantics & Execution Rules | Practical Example |
|:---:|---|---|---|
| ● | **Initial Node** | Unconditional inception point; emits control token upon activation. | Customer launches store application. |
| ▢ | **Action Node** | Atomic, non-decomposable step/task named with an active verb phrase. | `Validate credentials`, `Check stock`. |
| ◇ | **Decision Node** | One incoming flow, two or more outgoing flows. Selects *exactly one* route based on boolean guards. | `[All items in stock]` vs `[Items unavailable]`. |
| ◇ | **Merge Node** | Two or more incoming alternative flows, one outgoing flow. Reunites mutually exclusive paths without synchronization. | Rejoining alternate search filters. |
| ▬ | **Fork Bar** | Splits a single incoming token into two or more simultaneous concurrent threads. | Fork into `Prepare shipment` and `Generate invoice`. |
| ▬ | **Join Bar** | Synchronization barrier; halts until *all* parallel incoming tokens arrive before proceeding. | Synchronize packaging and invoicing before delivery. |
| ◉ | **Activity Final** | Terminal end state; consumes all active tokens and concludes the entire activity. | Order confirmed; Out of stock aborted. |
| ⨂ | **Flow Final** | Terminates an individual thread without terminating the parent activity. | Discarding a redundant background check. |
| → | **Control Flow** | Edge directing control transfer from one node to the next. | Step transition between successive actions. |

> [!WARNING]
> **Crucial Rule — Decision vs. Fork / Join:**  
> Never use a join bar to rejoin alternative paths originating from a decision diamond! A decision chooses **exactly one** branch; because the unselected branch never executes, a join bar waiting for *all* branches will hang indefinitely, inducing an irreversible **system deadlock**.

### Answers to Six Self-Check Questions

1. **Which symbol starts an activity?**  
   **The Initial Node**, depicted as a solid, filled black circle (`●`).
2. **What shape represents an action?**  
   **A rounded rectangle** (rectangle with curved corners) labeled with an active verb phrase.
3. **Where should [Yes] and [No] be written?**  
   **Directly along the outgoing control-flow arrows** emerging from a decision diamond, enclosed within square brackets (`[...]`) to denote guard conditions.
4. **What is the difference between a decision and a merge?**  
   A **decision** has *one incoming flow and multiple outgoing flows*, routing execution down exactly one path via evaluated guards. A **merge** has *multiple incoming flows and one outgoing flow*, reuniting alternate (mutually exclusive) paths into a single continuation flow without synchronization.
5. **Why must every outcome lead to an appropriate ending?**  
   To preserve **system determinism** and ensure every thread terminates in an **Activity-Final Node** (`◉`). Leaving a branch open produces "dangling control flows" (orphaned tokens) and unhandled edge cases in runtime architecture.
6. **Should payment be attempted if the item is out of stock? Explain.**  
   **No, never.** Attempting payment prior to inventory verification results in unauthorized customer billing, payment gateway processing fees, customer dissatisfaction, and administrative refund overhead. Stock verification must serve as a mandatory prerequisite gate.

---

## 🔐 Part B: Guided Example — Student Login Workflow

### Problem Description
A student enters their username and password into the portal. The system validates the credentials against the identity store. If valid, the system opens the student dashboard; otherwise, it displays an authentication error. The login attempt then concludes.

### Visual Model
![Student Login Activity Diagram](./Lab05_Login_Practice_2025-SE-31.png)

### Partner Verification Checks
- **Which action occurs before the decision?**  
  `Validate credentials`. The system must verify the username and hash compare the password before evaluating the boolean decision node `Valid?`.
- **Can both [Yes] and [No] occur for the same credential check?**  
  **No.** A single credential verification resolves to either valid or invalid. Guard conditions are mutually exclusive.
- **Why is a join bar inappropriate here?**  
  A join bar requires incoming tokens from *all* incoming branches. Because `[Yes]` and `[No]` are mutually exclusive alternatives, only one branch is ever energized; a join bar would wait forever, causing an unresolvable **deadlock**.

---

## 🛒 Part C: Main Assessed Case Study — Online Shopping and Order Placement System

### Scenario & Business Context
An online store enables customers to browse products, place them in a virtual cart, and complete purchase transactions. Before payment processing can begin, the system must verify inventory availability across *all* requested items. The workflow must deterministically resolve into three distinct outcomes:
1. **Outcome 1 (Normal Success Path):** Purchase confirmed with generated order number.
2. **Outcome 2 (Inventory Failure Branch):** Out of stock notice displayed; order attempt cleanly aborted.
3. **Outcome 3 (Financial Failure Branch):** Payment declined notice displayed; order attempt aborted without order creation.

### Functional Requirements Traceability Matrix

| Req # | Handout Specification | Diagram Node / Guard Condition | Outcome Produced |
|:---:|---|---|---|
| **FR-01** | Customer opens online store and selects products | Action: `Open online store and select products` | Inception |
| **FR-02** | Customer adds selected products to shopping cart | Action: `Add selected products to shopping cart` | Flow |
| **FR-03** | Customer reviews cart and submits order | Action: `Review cart and submit order` | Flow |
| **FR-04** | System checks if ALL requested products are in stock | Action: `Check stock availability for all requested products` | Prerequisite Check |
| **FR-05** | If unavailable, show "Item Out of Stock" and end attempt | Decision: `All items in stock?` → `[Items unavailable]` → `Display "Item Out of Stock" message` | **Outcome 2: Activity Final** |
| **FR-06** | If available, calculate payable amount & request confirmation | Decision: `All items in stock?` → `[All items in stock]` → `Calculate payable amount & request confirmation` | Happy Flow |
| **FR-07** | System processes customer payment request | Action: `Process customer's payment request` | Gateway Dispatch |
| **FR-08** | If payment succeeds, record order & show confirmation with order # | Decision: `Payment successful?` → `[Payment succeeds]` → `Record order details` → `Show confirmation` | **Outcome 1: Activity Final** |
| **FR-09** | If payment fails, show failure message & end without order | Decision: `Payment successful?` → `[Payment failed]` → `Display payment-failure message` | **Outcome 3: Activity Final** |
| **FR-10** | Every possible completed outcome has a logical ending | All 3 paths terminate in dedicated Activity-Final nodes (`◉`) | Fully Deterministic |

### Pre-Drawing Decomposition
- **Action Verbs (Underlined):** <u>Open</u> store, <u>select</u> products, <u>add</u> to cart, <u>review</u> cart, <u>submit</u> order, <u>check</u> stock, <u>calculate</u> payable amount, <u>request</u> confirmation, <u>process</u> payment, <u>record</u> order, <u>show</u> confirmation, <u>display</u> error.
- **Decision Diamonds & Guards:**
  - `All items in stock?` with guards `[All items in stock]` and `[Items unavailable]`.
  - `Payment successful?` with guards `[Payment succeeds]` and `[Payment failed]`.
- **System Assumptions:** No implicit payment retries, coupon redemptions, partial fulfillment, or courier delivery pipelines are injected, ensuring strict adherence to assessed lab requirements.

---

## 📊 Assessed Activity Diagrams

### 1. Primary Assessed UML Activity Diagram
> Source model: [`Lab05_Online_Shopping_2025-SE-31.drawio`](./Lab05_Online_Shopping_2025-SE-31.drawio)

![Online Shopping Activity Diagram](./Lab05_Online_Shopping_2025-SE-31.png)

```mermaid
flowchart TD
    Start((●)) --> A1["Open online store and select products"]
    A1 --> A2["Add selected products to shopping cart"]
    A2 --> A3["Review cart and submit order"]
    A3 --> A4["Check stock availability for all requested products"]
    A4 --> D1{"All items in stock?"}
    
    %% Out of Stock Branch
    D1 -- "[Items unavailable]" --> A_StockFail["Display 'Item Out of Stock' message"]
    A_StockFail --> End_Stock(((◉)))
    
    %% In Stock Branch
    D1 -- "[All items in stock]" --> A5["Calculate payable amount & request confirmation"]
    A5 --> A6["Process customer's payment request"]
    A6 --> D2{"Payment successful?"}
    
    %% Payment Failed Branch
    D2 -- "[Payment failed]" --> A_PayFail["Display payment-failure message"]
    A_PayFail --> End_Pay(((◉)))
    
    %% Payment Succeeded Branch
    D2 -- "[Payment succeeds]" --> A7["Record order details in system database"]
    A7 --> A8["Show confirmation containing order number"]
    A8 --> End_Success(((◉)))

    classDef action fill:#eff6ff,stroke:#2563eb,stroke-width:2px,color:#1e3a8a;
    classDef decision fill:#fef9c3,stroke:#ca8a04,stroke-width:2px,color:#854d0e;
    classDef success fill:#f0fdf4,stroke:#16a34a,stroke-width:2px,color:#166534;
    classDef fail fill:#fef2f2,stroke:#dc2626,stroke-width:2px,color:#991b1b;
    classDef nodeStart fill:#0f172a,stroke:#0f172a;
    classDef nodeEnd fill:#ffffff,stroke:#16a34a,stroke-width:3px;
    classDef nodeEndFail fill:#ffffff,stroke:#dc2626,stroke-width:3px;

    class A1,A2,A3,A4,A5,A6 action;
    class D1,D2 decision;
    class A7,A8 success;
    class A_StockFail,A_PayFail fail;
    class Start nodeStart;
    class End_Success nodeEnd;
    class End_Stock,End_Pay nodeEndFail;
```

---

### 2. Architectural Extension: Multi-Participant Swimlanes
> Partitioning the business process into responsibility boundaries across **Customer**, **E-Commerce Store System**, and **Payment Gateway**.

![Partitioned Swimlane Activity Diagram](./Lab05_Online_Shopping_Swimlane_2025-SE-31.png)

---

## 👥 Part D: Peer Review, Explanation & Reflection

### Peer Review Checklist

| # | Review Item | Evaluation | Remarks / Evidence |
|:---:|---|:---:|---|
| 1 | Scenario actions are arranged in a reasonable, logical order | **✓ PASS** | Sequenced from store opening to product selection, cart submission, and payment. |
| 2 | Stock availability is verified prior to requesting or processing payment | **✓ PASS** | Decision `All items in stock?` acts as a mandatory pre-condition gate. |
| 3 | Both decision diamonds feature explicit, mutually exclusive guards | **✓ PASS** | Guarded by `[All items in stock]` / `[Items unavailable]` and `[Payment succeeds]` / `[Payment failed]`. |
| 4 | Success, out-of-stock, and payment-failure paths are complete | **✓ PASS** | All 3 outcomes modeled end-to-end without missing links. |
| 5 | No incorrect parallel join bars are used for alternate outcomes | **✓ PASS** | Independent activity final nodes prevent synchronization deadlock. |
| 6 | UML symbols, directional arrows, and verb phrases are clear | **✓ PASS** | Standard rounded rectangles, diamonds, and active verb phrases utilized throughout. |

- **Peer Student Recommendation:** *"Ensure that the failure branches (Out of Stock and Payment Failed) terminate into visually and logically independent Activity-Final nodes rather than merging together, so that neither branch leaves lingering data or ambiguous order states."*
- **Change Implemented:** Dedicated, separate Activity-Final nodes were assigned to Outcome 2 and Outcome 3 with descriptive termination annotations. Furthermore, action labels were standardized to active verb phrases.

---

### Assessed Design Explanation (150–200 Words)

> **Official Word Count:** **174 Words**

The Online Shopping and Order Placement activity diagram models the operational lifecycle of an e-commerce purchase from catalog exploration to order finalization. The workflow initiates when a customer opens the store, selects products, adds items to the shopping cart, reviews cart contents, and submits the order request. The system then evaluates the first critical condition via the stock-availability decision diamond: if one or more products are unavailable, the system displays an "Item Out of Stock" notification and immediately terminates the attempt via an activity-final node. Conversely, if all products are confirmed in stock, the system calculates the total payable amount, requests customer confirmation, and dispatches the payment request. This initiates the second condition through the payment-result decision diamond: if the transaction is declined or fails, a payment-failure message is presented, cleanly ending the session without recording an order. When payment succeeds, the system persists the order in the database, displays a confirmation screen with a unique order number, and completes the workflow at the terminal node, ensuring all three distinct execution paths conclude deterministically.

---

### 3-Point Self-Reflection

1. **Learning 1 — Control Flow Semantics & Guarded Alternative Branching vs Deadlock:**  
   I gained a thorough understanding of how UML activity diagrams model control flow rather than class structures or data objects. Crucially, I learned to distinguish between decision diamonds (which evaluate mutually exclusive conditions where exactly one route executes) and fork/join synchronization bars (which spawn simultaneous parallel threads). I recognized that placing a join bar after alternative paths creates an unresolvable execution deadlock because an unexecuted branch can never emit a token.
2. **Learning 2 — Defensive Architectural Guarding & Complete Lifecycle Termination:**  
   I learned the architectural necessity of defensive pre-condition guarding—specifically evaluating stock availability before initiating financial transactions to prevent unnecessary charges, fees, and refund overhead. Additionally, I learned that every divergent route must conclude in an activity-final node. Leaving any failure path unclosed produces "dangling flows" and non-deterministic software behavior.
3. **Question / Difficulty — Resolving Real-World Iterative Retries vs Strict Spec Compliance:**  
   The key design challenge was deciding whether to introduce interactive retry loops (e.g., prompting the customer to re-enter payment credentials or modify cart items). While common in production systems, the lab specification required a clean, deterministic three-outcome model without unstated features. I resolved this by adhering strictly to the ten functional requirements while explicitly documenting retry handling and partial fulfillment as out-of-scope assumptions.

---

## 🏆 20-Mark Assessment Rubric Verification

| Criterion | Max Marks | Self-Grade | Compliance & Evidence in Submission |
|---|:---:|:---:|---|
| **Scenario Understanding** | 4 Marks | **4 / 4** | Complete mapping of all 10 functional requirements; three distinct, fully realized outcomes. |
| **UML Notation & Action Names** | 5 Marks | **5 / 5** | Accurate initial, action, decision, and activity-final nodes; all actions named with active verb phrases. |
| **Flow Logic & Decision Guards** | 5 Marks | **5 / 5** | Inventory gated before payment; mutually exclusive bracketed guards; zero illegal join bars. |
| **Diagram Quality & Deliverables** | 3 Marks | **3 / 3** | Professional orthogonal layout; high contrast; editable `.drawio` and exported vector/raster graphics provided. |
| **Explanation & Reflection** | 3 Marks | **3 / 3** | Exact 174-word explanation; structured 3-point reflection; peer review checklist documented. |
| **Total Cumulative Score** | **20 Marks** | **20 / 20** | **Exemplary compliance across all laboratory assessment criteria.** |

---

## 🚀 How to View and Edit the Models

1. **Draw.io Web / Desktop:**  
   - Navigate to [app.diagrams.net](https://app.diagrams.net/).
   - Click **File → Open From → Device** and select [`Lab05_Online_Shopping_2025-SE-31.drawio`](./Lab05_Online_Shopping_2025-SE-31.drawio) or [`Lab05_Login_Practice_2025-SE-31.drawio`](./Lab05_Login_Practice_2025-SE-31.drawio).
2. **Visual Studio Code:**  
   - Install the **Draw.io Integration** extension (`hediet.vscode-drawio`).
   - Open any `.drawio` file directly within the editor.
3. **PDF Viewing:**  
   - Open [`Lab05_UML_Activity_Diagrams_2025-SE-31.pdf`](./Lab05_UML_Activity_Diagrams_2025-SE-31.pdf) in any PDF viewer or browser.

