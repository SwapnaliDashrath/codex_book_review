"""Stand-in for the legacy pricing code (reviewer's example, not from the chapter).

The odd one-cent step is the kind of 'strange special case' the chapter talks
about: nobody remembers why it is there, but invoices depend on it.
"""
import math


def legacy_price(price, discount=0.0):
    if discount:
        return math.floor(price * (1 - discount) * 100 - 1) / 100
    return price
