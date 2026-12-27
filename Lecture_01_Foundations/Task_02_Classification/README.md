# Architecture or detailed design?

*PDF pages 11–17 · The repeated slides reveal six answers.*

| Decision | Classification | Reason |
|---|---|---|
| One deployable application or multiple services | Architecture | This sets deployment boundaries and determines which calls cross a network. |
| Represent money as a value object | Detailed design | One type keeps an amount and currency together and can reject invalid operations. |
| Exchange events between major subsystems | Architecture | Producers and consumers must agree on event formats, delivery and recovery. |
| Extract reusable validation policies | Detailed design | Classes can share a rule while keeping screen logic separate. |
| Replicate the database across zones | Architecture | Data placement changes failover, latency and operating costs. |
| Use Strategy for fee calculations | Detailed design | Billing can select a calculation through a common interface. |

**Boundary case.** A Money class inside Billing is a local choice. Once every service stores and exchanges amounts in the same wire format, changing that format needs coordination across services. That shared contract has architectural impact.
