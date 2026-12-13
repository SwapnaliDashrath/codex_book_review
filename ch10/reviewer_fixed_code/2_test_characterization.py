from legacy_pricing import legacy_price  # the old code, imported unchanged
# characterization test: pin the CURRENT behavior, before any change
def test_legacy_discount_rounding_is_preserved():
    # we do not know why it rounds this way. we know it does.
    # this test exists to scream if a "cleanup" changes it.
    assert legacy_price(100, discount=0.1) == 89.99   # not 90.00
