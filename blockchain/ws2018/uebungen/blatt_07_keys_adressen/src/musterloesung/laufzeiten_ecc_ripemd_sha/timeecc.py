import timeit


def testtimer(rep=1, num=1):
    t = timeit.Timer(
"""
from fastecdsa import keys, curve
for i in range(1000):
    keys.get_public_key(0x112233445566778899aabbccddeeffffeeddccbbaa9988776655443322111234, curve.secp256k1)
"""
    )
    print(t.repeat(repeat=rep, number=num))
