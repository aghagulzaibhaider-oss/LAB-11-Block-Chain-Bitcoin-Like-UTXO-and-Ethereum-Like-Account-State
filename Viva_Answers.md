# Lab 11 Viva Answers

**Name:** Agha Gulzaib Haider | **Roll No:** 132251028
**Topic:** Bitcoin-Like UTXO and Ethereum-Like Account State

## Required questions

**Q1. What is a UTXO?**
An unspent transaction output: a discrete, value-bearing output that
has not yet been spent and can be used as an input to a future
transaction.

**Q2. How is change represented?**
As a new output that returns the unspent remainder
(input - amount - fee) to an address controlled by the sender. Here:
1000 - 700 - 50 = 250.

**Q3. Why keep Ethereum account nonces?**
A nonce orders a sender's transactions and prevents reuse (replay) of
an already accepted transaction. A transaction is valid only if its
nonce equals the sender's current nonce.

## Extra questions you may be asked

**Q4. Why is a whole UTXO consumed instead of part of it?**
Outputs are indivisible. To spend part of one, the full output is
consumed and a change output returns the rest to the sender.

**Q5. How does the UTXO model stop double-spending?**
Once spent, the output is removed from the set of unspent outputs, so
a second transaction referencing it is rejected.

**Q6. How does the account model stop double-spending and replay?**
The balance is checked (amount + fee must not exceed it) and the nonce
must match. After a transfer the nonce increases, so the same
transaction cannot be applied twice.

**Q7. How is the fee computed in each model?**
UTXO: fee = total inputs - total outputs (implicit). Account: the fee
is deducted from the sender's balance along with the amount.

**Q8. What are the results of the lab?**
UTXO: Bob 700, Alice change 250, fee 50. Account: Alice 290
(nonce 1), Bob 700. Both the double-spend and the nonce replay were
rejected.

**Q9. What does this simulation leave out?**
Digital signatures, script execution, real address formats, real
Ethereum gas pricing, mempool and consensus. The units and the
10-unit fee are invented.

**Q10. Which model is simpler to reason about for balances?**
The account model, because a balance is stored directly. UTXO
requires summing the outputs an address owns, but it makes spent
state explicit and transactions easy to validate independently.

## One-line summary
UTXO deletes spent outputs and creates new ones (with change); the
account model updates balances and uses a nonce. Both prevent
double-spending, by different mechanisms.
