# Task 03 · Five-minute concept check

All answers follow the same request to register for SDA.

1. **Why is a sequence time ordered?** The portal can only confirm registration after the service accepts the request and saves the enrollment. Reading from top to bottom makes an early confirmation easy to spot.
2. **What does a lifeline represent?** One participant over the course of the interaction. The vertical dashed line below RegistrationService connects the receipt of the enrollment request to its checks and reply.
3. **How does workflow differ from object messages?** A workflow asks which path follows a full course. It leads to a rejection notice. A sequence names the participants involved in that path. RegistrationService returns Full to the portal, which informs the student.
4. **Why use several diagrams?** A use case captures the student's goal. A class diagram identifies the enrollment record. An activity diagram shows the alternatives, a sequence shows who performs each step, and a state machine explains when a confirmed enrollment can become dropped.
5. **Is a sequence diagram an entity–relationship diagram?** No. An ER diagram can show that many students take many courses through enrollment records. A sequence diagram can show the order of calls for one registration attempt.

[Compare the registration views](../Task_02_Registration/)
