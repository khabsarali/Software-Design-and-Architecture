# Part A · Six notation checks

An activity diagram shows how a workflow proceeds. Follow each arrow to see what can happen next.

1. **What starts the activity?** A filled circle marks the initial node.
2. **What represents an action?** A rounded rectangle holds a verb phrase such as “Validate credentials.”
3. **Where do [Yes] and [No] go?** Write each guard beside the outgoing arrow it controls. Put the question inside the diamond.
4. **How do decisions and merges differ?** A decision selects one outgoing route. A merge lets any incoming alternative continue along a common route without waiting for the others.
5. **Why give every outcome an ending?** A clear ending tells the reader when this attempt stops. For example, the out-of-stock message must end the attempt so it cannot fall through to payment.
6. **Should the store attempt payment for an unavailable item?** No. The store needs enough stock for the entire cart. Even if two of three products are available, the order cannot proceed.

[Next · Student login](../02-Student-Login/)
