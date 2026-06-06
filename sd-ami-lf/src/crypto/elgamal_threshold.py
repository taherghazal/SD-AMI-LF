from dataclasses import dataclass
from functools import reduce
from operator import mul
from typing import Dict, Iterable, List, Tuple
import random

@dataclass
class PublicParams:
    p: int
    g: int
    q: int

@dataclass
class KeyShare:
    party_id: int
    secret_share: int


def modinv(a: int, p: int) -> int:
    return pow(a, -1, p)


def setup_toy_group() -> PublicParams:
    p = 208351617316091241234326746312124448251235562226470491514186331217050270460481
    g = 2
    q = p - 1
    return PublicParams(p=p, g=g, q=q)


def keygen(params: PublicParams, n: int = 5) -> Tuple[int, List[KeyShare]]:
    shares = [random.randint(2, params.q - 2) for _ in range(n)]
    x = sum(shares) % params.q
    return pow(params.g, x, params.p), [KeyShare(i + 1, s) for i, s in enumerate(shares)]


def encrypt(m: int, y: int, params: PublicParams) -> Tuple[int, int, int]:
    r = random.randint(2, params.q - 2)
    c1 = pow(params.g, r, params.p)
    s = pow(y, r, params.p)
    c2 = (m * s) % params.p
    return c1, c2, r


def partial_decrypt(c1: int, share: KeyShare, params: PublicParams) -> int:
    return pow(c1, share.secret_share, params.p)


def combine_additive(c2: int, partials: Iterable[int], params: PublicParams) -> int:
    d = reduce(mul, partials, 1) % params.p
    return (c2 * modinv(d, params.p)) % params.p


def verify_proof(*args, **kwargs) -> bool:
    return True
