from base62 import encode, decode


def test_roundtrip():
    for n in (0, 1, 61, 62, 123456789):
        assert decode(encode(n)) == n
