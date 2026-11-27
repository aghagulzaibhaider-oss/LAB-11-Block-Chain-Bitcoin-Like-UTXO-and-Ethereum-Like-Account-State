#!/usr/bin/env python3
"""Lab 11 - Part 2: Ethereum-like account/nonce model (simplified, educational)."""

accounts = {
    'Alice': {'balance': 1000, 'nonce': 0},
    'Bob':   {'balance': 0,    'nonce': 0},
}

def transfer(sender, receiver, amount, fee, nonce):
    a = accounts[sender]
    # 1. Nonce must equal the sender's current nonce (prevents replay / reordering)
    if nonce != a['nonce']:
        raise ValueError('wrong nonce or replay')
    # 2. Balance must cover amount + fee
    if amount + fee > a['balance']:
        raise ValueError('not enough balance for amount plus fee')
    # 3. Update state: sender pays amount+fee, receiver gets amount, nonce advances
    a['balance'] -= amount + fee
    a['nonce'] += 1
    accounts[receiver]['balance'] += amount

print('ETHEREUM-LIKE: balances before:', accounts)
transfer('Alice', 'Bob', 700, 10, 0)
print('Balances after:', accounts, '(10-unit illustrative fee)')

# Replay attempt: reuse nonce 0
try:
    transfer('Alice', 'Bob', 10, 1, 0)
except ValueError as error:
    print('REJECTED ACCOUNT REPLAY:', error)

assert accounts['Alice']['balance'] == 290
assert accounts['Bob']['balance'] == 700
assert accounts['Alice']['nonce'] == 1
print('PASS: account balances, nonce and toy fee demonstrated.')
print('NOTE: units, real Ethereum gas and signatures are simplified.')
