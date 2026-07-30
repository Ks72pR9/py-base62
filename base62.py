"""Base62 integer encode/decode. Standard library only."""
_A = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encode(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return "0"
    out = []
    while n:
        n, r = divmod(n, 62)
        out.append(_A[r])
    return "".join(reversed(out))


def decode(s):
    n = 0
    for c in s:
        n = n * 62 + _A.index(c)
    return n
