#!/usr/bin/env python3
"""Lab 11 - Part 1: Bitcoin-like UTXO model (simplified, educational)."""
from dataclasses import dataclass

@dataclass(frozen=True)
class UTXO:
    id: str      # "transaction_id:output_index"
    owner: str
    value: int

# Starting state: one unspent output of 1000 units owned by Alice
utxos = {'genesis:0': UTXO('genesis:0', 'Alice', 1000)}

def spend(input_id, receiver, amount, fee, tx_id='tx1'):
    # 1. Input must exist (i.e. be unspent)
    if input_id not in utxos:
        raise ValueError('input already spent or not found')
    selected = utxos[input_id]
    # 2. Conservation rule: input = amount + fee + change
    change = selected.value - amount - fee
    if amount <= 0 or fee < 0 or change < 0:
        raise ValueError('insufficient input value')
    # 3. Consume the input entirely (UTXOs are never partially spent)
    del utxos[input_id]
    # 4. Create new outputs
    utxos[f'{tx_id}:0'] = UTXO(f'{tx_id}:0', receiver, amount)
    if change:
        utxos[f'{tx_id}:1'] = UTXO(f'{tx_id}:1', selected.owner, change)
    return change

print('BITCOIN-LIKE: source UTXO = 1000 units; extended amount=700 fee=50')
change = spend('genesis:0', 'Bob', 700, 50)
print('Outputs:')
for u in utxos.values():
    print('  ', u)
print('fee = 50, change =', change)
print('Check: 700 + 250 + 50 =', 700 + change + 50)

# Double-spend attempt: genesis:0 no longer exists
try:
    spend('genesis:0', 'Eve', 600, 0, tx_id='tx2')
except ValueError as error:
    print('REJECTED DOUBLE-SPEND:', error)

assert change == 250
assert utxos['tx1:0'].value == 700 and utxos['tx1:1'].value == 250
print('PASS: UTXO spend, change and double-spend rejection demonstrated.')
