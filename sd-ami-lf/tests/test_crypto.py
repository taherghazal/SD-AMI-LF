from src.crypto.elgamal_threshold import setup_toy_group, keygen, encrypt, partial_decrypt, combine_additive


def test_threshold_flow():
    params = setup_toy_group()
    y, shares = keygen(params, n=3)
    m = 12345
    c1, c2, _ = encrypt(m, y, params)
    partials = [partial_decrypt(c1, s, params) for s in shares]
    recovered = combine_additive(c2, partials, params)
    assert recovered == m
