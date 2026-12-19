import os
import math
import random
from math import gcd

random.seed(1)


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False
    # Miller-Rabin for 64-bit
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        ok = False
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                ok = True
                break
        if not ok:
            return False
    return True


def brent(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    y = random.randrange(1, n)
    c = random.randrange(1, n)
    m = random.randrange(1, n)
    g = r = q = 1
    ys = 0
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            lim = min(m, r - k)
            for _ in range(lim):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
            k += m
        r <<= 1
    if g == n:
        while True:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
            if g > 1:
                break
    if g == n:
        return brent(n)
    return g


def factor(n: int, fac: dict):
    if n == 1:
        return
    if is_probable_prime(n):
        fac[n] = fac.get(n, 0) + 1
        return
    d = n
    while d == n:
        d = brent(n)
    factor(d, fac)
    factor(n // d, fac)


def sum_divisors(n: int) -> int:
    if n == 1:
        return 1
    fac = {}
    # trial small primes first for speed, then Pollard-Brent
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            fac[p] = e
    if n > 1:
        factor(n, fac)
    res = 1
    for p, e in fac.items():
        res *= (p ** (e + 1) - 1) // (p - 1)
    return res


def main():
    in_dir = '/input'
    out_dir = '/output'
    name = next(fn for fn in os.listdir(in_dir) if fn.endswith('.in'))
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read().replace(b'\r', b'')
    nums = []
    val = 0
    in_num = False
    for b in data:
        if 48 <= b <= 57:
            val = val * 10 + (b - 48)
            in_num = True
        else:
            if in_num:
                nums.append(val)
                val = 0
                in_num = False
    if in_num:
        nums.append(val)
    N = nums[0]
    xs = nums[1:1 + N]
    out_lines = [str(sum_divisors(x)) for x in xs]
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w', newline='\n') as f:
        f.write('\n'.join(out_lines))
        f.write('\n')


if __name__ == '__main__':
    main()
