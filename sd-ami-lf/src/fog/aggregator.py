from typing import List
from src.crypto.elgamal_threshold import partial_decrypt, combine_additive


def aggregate_ciphertexts(ciphertexts: List[tuple], p: int):
    c1 = 1
    c2 = 1
    for a, b, *_ in ciphertexts:
        c1 = (c1 * a) % p
        c2 = (c2 * b) % p
    return c1, c2


def threshold_decrypt(c1: int, c2: int, shares, params):
    partials = [partial_decrypt(c1, s, params) for s in shares]
    return combine_additive(c2, partials, params)
