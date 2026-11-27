import timeit


def testtimer(rep=1, num=1):
    t = timeit.Timer(
    """
from hashlib import new as nh

for i in range(10000):
    h = nh("ripemd160")
    h.update(i.to_bytes(32, "big"))
    h.hexdigest()
    """
    )
    print(t.repeat(repeat=rep, number=num))
