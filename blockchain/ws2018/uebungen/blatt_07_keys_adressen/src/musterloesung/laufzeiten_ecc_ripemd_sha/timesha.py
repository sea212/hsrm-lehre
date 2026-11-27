import timeit


def testtimer(rep=1, num=1):
    t = timeit.Timer(
    """
import hashlib

for i in range(10000):
    #h = hashlib.md5(line).hexdigest()
    #h = hashlib.sha1(line).hexdigest()
    h = hashlib.sha256(i.to_bytes(32, "big")).hexdigest()
    #h = hashlib.sha512(line).hexdigest()
    """
    )
    print(t.repeat(repeat=rep, number=num))
