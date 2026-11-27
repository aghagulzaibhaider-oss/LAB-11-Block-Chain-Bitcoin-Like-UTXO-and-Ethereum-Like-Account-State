# Lab 11: Bitcoin-Like UTXO and Ethereum-Like Account State

**Name:** Agha Gulzaib Haider
**Roll No:** 132251028
**Course:** Introduction to Blockchain
**Date:** 27 November 2026

## Purpose
This lab compares the two main ways a blockchain tracks ownership:

- **UTXO model (Bitcoin-like):** value is held as unspent transaction
  outputs. A transaction consumes whole outputs and creates new ones
  (the receiver's output plus a change output).
- **Account model (Ethereum-like):** each account stores a balance and
  a nonce. A transaction changes balances and increases the sender's
  nonce, which prevents replay.

Both models charge fees but follow different rules. This is a
simplified, educational simulation: no network calls and no real
currency.

## Files
| File | Description |
|---|---|
| `Lab11_Final_Colab.ipynb` | Complete notebook with all steps, tables and explanation |
| `solution.py` | Combined Python solution (UTXO + account model) |
| `README.md` | This file |
| `Viva_Answers.md` | Viva questions and model answers |
| PDF export | Printed notebook with outputs (submission evidence) |

## How to run (Google Colab)
1. Open colab.research.google.com and upload `Lab11_Final_Colab.ipynb`
   (File -> Open notebook -> Upload).
2. Choose Runtime -> Run all.
3. To run the script on its own:
   ```
   !python3 solution.py
   !python3 -m py_compile solution.py && echo "Compiled OK"
   ```

## How to run (Linux terminal)
```
python3 solution.py
python3 -m py_compile solution.py
```
Requires Python 3 only. No extra packages.

## What the code does
**UTXO model**
1. Alice owns one output `genesis:0` worth 1000.
2. She pays Bob 700 with a fee of 50, so change = 1000 - 700 - 50 = 250.
3. The input is deleted. New outputs: `tx1:0` (Bob, 700) and
   `tx1:1` (Alice, 250). The 50 left unclaimed is the fee.
4. Spending `genesis:0` again is rejected (double-spend).

**Account model**
1. Alice has balance 1000 (nonce 0). Bob has 0.
2. Alice sends 700 with a fee of 10: Alice = 290, Bob = 700, and
   Alice's nonce becomes 1.
3. Reusing nonce 0 is rejected (replay).

## Expected output
| Item | UTXO model | Account model |
|---|---|---|
| Before | Alice UTXO = 1000 | Alice 1000, Bob 0 |
| Action | Pay Bob 700, fee 50 | Send 700, fee 10 |
| Alice after | 250 (change) | 290 (nonce 1) |
| Bob after | 700 (new UTXO) | 700 |
| Fee | 50 (inputs - outputs) | 10 (from sender) |
| Reuse attempt | Rejected: spent | Rejected: wrong nonce |

The script ends with `PASS` and the compile check prints `Compiled OK`.

## Limitations
Units and the 10-unit fee are invented. The model has no signatures,
script execution, real address formats, real Ethereum gas pricing,
mempool or consensus. The script uses global data and starts from fixed
balances, so results are the same on every run.

## Rubric coverage (20 marks)
Linux setup (3), correct execution (5), extension implementation (5),
technical explanation (5), clear and safe submission (2).
