# Algorithm Mapping from Attachment

The attached algorithm is implemented as a research-oriented simulation in `src/crypto/elgamal_threshold.py` and `src/fog/aggregator.py`.

## Phase 1: Partial decryption by each party
- For each party `j`, compute `d_j = c1 ^ s_j mod p`.
- Produce a placeholder proof object representing proof of correct exponentiation.
- Send `(d_j, pi_j)` to the aggregator.

## Phase 2: Verification at aggregator
- Verify each proof before accepting a decryption share.
- Reject invalid shares and request retransmission or replacement.

## Phase 3a: Combine additive shares
- Multiply all partial decryptions to reconstruct the shared exponent term.
- Recover the plaintext aggregate as `m = c2 * D^{-1} mod p`.

## Phase 3b: Shamir t-of-m extension
- Reserved for extending the current additive-share simulation to Lagrange-based threshold combination.
