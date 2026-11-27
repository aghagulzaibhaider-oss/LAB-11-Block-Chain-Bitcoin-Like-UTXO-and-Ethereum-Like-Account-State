#!/usr/bin/env python3
"""Lab 11 - Combined solution: UTXO (Bitcoin-like) vs Account (Ethereum-like)."""
import runpy, os
here = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.'
runpy.run_path(os.path.join(here, 'part1_utxo_bitcoin.py'))
print()
runpy.run_path(os.path.join(here, 'part2_account_ethereum.py'))
print()
print('PASS: UTXO ownership, account nonce and toy fees demonstrated.')
