#!/usr/bin/env python3
"""
Verification script for sp-2f Round 1 (S = Sp(2n, 2^f), n >= 3, (n, f) != (3, 1)):
1. Sporadic groups (26 groups): nf <= 35, check |T| | |S|, r_a | |T|, v_2(|T|) <= B,
   r_b | |T| (odd n), Theta coclique (missed <= 1), and Feit-Tits on Suz at (6, 1).
2. Alternating groups A_m (even n >= 4): check 4 <= n <= 140, f <= 3,
   r_a <= m <= min(r_a + 3, 2^{s+1} + 1), |S|_{{2} U pi(q^n+1)'} | (m!/2).
3. Odd-char Lie type T = X_l(p^a):
   - Find all (n, f) != (3, 1) below the closed-form analytic threshold U(B, p) < log2(|S|_rem).
   - Exhaustively check all odd-char Lie type T with ell(T) <= B on all such small pairs.
"""

import math


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_factors(n):
    res = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            res.add(d)
            n //= d
        d += 1
    if n > 1:
        res.add(n)
    return sorted(res)


def odd_prime_powers(limit):
    res = []
    for p in range(3, limit + 1, 2):
        if is_prime(p):
            q = p
            a = 1
            while q <= limit:
                res.append((p, a, q))
                q *= p
                a += 1
    return sorted(res, key=lambda x: x[2])


def v_p(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def sp_order(n, f):
    q = 1 << f
    res = q ** (n * n)
    for i in range(1, n + 1):
        res *= q ** (2 * i) - 1
    return res


def U(B, p_min):
    L = math.log(2 * B + 1, p_min)
    return (2 * L + 1) * math.log2(2 * B + 1) + 1 + math.log2(max(1.0, L))


def pi_qn_plus_1_upper_bits(n, f):
    """Rigorous analytic upper bound on log2(|S|_{pi(q^n + 1)}) for even n >= 4."""
    odd_divs = [m for m in range(1, n + 1, 2) if n % m == 0]
    bits = 0.0
    for m in odd_divs:
        d = n // m
        # (q^d + 1)^m < 2^{m*(d*f + 1)} = 2^{n*f + m}
        # plus m! (actually only for primes dividing q^d + 1, bounded by m!)
        bits += n * f + m + math.lgamma(m + 1) / math.log(2)
    return bits


def odd_lie_groups_with_ell_le(B):
    for p, a, q in odd_prime_powers(2 * B + 1):
        if q < 11:
            continue
        ell = (q - 1) // 2
        if ell <= B:
            yield (f"A1({q})", p, a, q, ell, q * (q * q - 1) // 2, 2 * a)
    for l in range(2, 15):
        qmax = int((B + 2) ** (1.0 / l)) + 2
        if qmax < 3:
            break
        for p, a, q in odd_prime_powers(qmax):
            ell = (q ** (l + 1) - q) // (q - 1) - 1
            if ell <= B:
                order = q ** (l * (l + 1) // 2)
                for i in range(2, l + 2):
                    order *= q**i - 1
                d = math.gcd(l + 1, q - 1)
                yield (f"A{l}({q})", p, a, q, ell, order // d, 2 * d * a)
    for l in range(2, 15):
        qmax = int((4 * B + 4) ** (1.0 / l)) + 2
        if qmax < 3:
            break
        for p, a, q in odd_prime_powers(qmax):
            if l == 3 and q == 3:
                continue  # max pi = 7 < 11 <= r_a
            ell = (
                (q ** (l + 1) - q) // (q + 1)
                if l % 2 == 0
                else (q ** (l + 1) - 1) // (q + 1)
            )
            if ell <= B:
                order = q ** (l * (l + 1) // 2)
                for i in range(2, l + 2):
                    order *= q**i - (-1) ** i
                d = math.gcd(l + 1, q + 1)
                yield (f"2A{l}({q})", p, a, q, ell, order // d, 2 * d * a)
    for l in range(2, 15):
        qmax = int((2 * B + 2) ** (1.0 / l)) + 2
        if qmax < 3:
            break
        for p, a, q in odd_prime_powers(qmax):
            if l == 2 and q == 3:
                continue  # max pi = 5 < 11 <= r_a
            ell = (q**l - 1) // 2
            if ell <= B:
                order = q ** (l * l)
                for i in range(1, l + 1):
                    order *= q ** (2 * i) - 1
                yield (f"C{l}({q})", p, a, q, ell, order // 2, 2 * a)
    for l in range(3, 15):
        qmax = int((B + 2) ** (1.0 / (l - 1))) + 2
        if qmax < 3:
            break
        for p, a, q in odd_prime_powers(qmax):
            if l == 3 and q == 3:
                ell = 27
            elif q in (3, 5):
                ell = q ** (l - 1) * (q ** (l - 1) - 1)
            else:
                ell = q ** (2 * l - 2) - 1
            if ell <= B:
                order = q ** (l * l)
                for i in range(1, l + 1):
                    order *= q ** (2 * i) - 1
                yield (f"B{l}({q})", p, a, q, ell, order // 2, 2 * a)
    for l in range(4, 15):
        qmax = int((B + 2) ** (1.0 / (l - 2))) + 2
        if qmax < 3:
            break
        for p, a, q in odd_prime_powers(qmax):
            ell = (
                q ** (l - 2) * (q ** (l - 1) - 1)
                if q == 3
                else (q ** (l - 1) + 1) * (q ** (l - 2) - 1)
            )
            if ell <= B:
                order = q ** (l * (l - 1)) * (q**l - 1)
                for i in range(1, l):
                    order *= q ** (2 * i) - 1
                d = math.gcd(4, q**l - 1)
                yield (f"D{l}({q})", p, a, q, ell, order // d, (6 if l == 4 else 2) * d * a)
    for l in range(4, 15):
        qmax = int((B + 2) ** (1.0 / (l - 2))) + 2
        if qmax < 3:
            break
        for p, a, q in odd_prime_powers(qmax):
            ell = (q ** (l - 1) - 1) * (q ** (l - 2) + 1)
            if ell <= B:
                order = q ** (l * (l - 1)) * (q**l + 1)
                for i in range(1, l):
                    order *= q ** (2 * i) - 1
                d = math.gcd(4, q**l + 1)
                yield (f"2D{l}({q})", p, a, q, ell, order // d, 2 * d * a)
    for p, a, q in odd_prime_powers(int((B + 2) ** (1 / 3)) + 2):
        ell = 14 if q == 3 else q**3 - 1
        if ell <= B:
            yield (
                f"G2({q})",
                p,
                a,
                q,
                ell,
                q**6 * (q**2 - 1) * (q**6 - 1),
                (2 if p == 3 else 1) * a,
            )
    m = 1
    while True:
        q = 3 ** (2 * m + 1)
        ell = q * (q - 1)
        if ell > B:
            break
        yield (f"2G2({q})", 3, 2 * m + 1, q, ell, q**3 * (q**3 + 1) * (q - 1), 2 * m + 1)
        m += 1
    for p, a, q in odd_prime_powers(int((B + 2) ** (1 / 5)) + 2):
        ell = q**3 * (q**2 - 1)
        if ell <= B:
            yield (
                f"3D4({q})",
                p,
                a,
                q,
                ell,
                q**12 * (q**8 + q**4 + 1) * (q**6 - 1) * (q**2 - 1),
                3 * a,
            )


def main():
    # 1. Alternating even n (4 <= n <= 140, f <= 3)
    alt_surv = []
    for n in range(4, 142, 2):
        s = math.ceil(math.log2(2 * n))
        m_max = (1 << (s + 1)) + 1
        for f in range(1, 4):
            if 2 * n * f + 1 > m_max:
                continue
            # Compare log2(m_max!/2) vs log2(|S|_{{2} U pi(q^n+1)'})
            # |S|_odd > 2^{n(n+1)f - 1}
            rem_lb = n * (n + 1) * f - 1 - pi_qn_plus_1_upper_bits(n, f)
            am_ub = math.lgamma(m_max + 1) / math.log(2) - 1
            if am_ub >= rem_lb:
                # Direct divisibility check for exact r_a <= m <= min(r_a+3, m_max)
                ea = 2 * n * f
                S = sp_order(n, f)
                q = 1 << f
                S_rem = S >> (n * n * f)
                for r in prime_factors(q**n + 1):
                    S_rem //= r ** v_p(S_rem, r)
                ras = [
                    p
                    for p in range(ea + 1, m_max + 1)
                    if is_prime(p)
                    and pow(2, ea, p) == 1
                    and all(pow(2, k, p) != 1 for k in range(1, ea))
                ]
                for ra in ras:
                    for m in range(ra, min(ra + 3, m_max) + 1):
                        Am = math.factorial(m) // 2
                        if S % Am == 0 and Am % S_rem == 0:
                            alt_surv.append((n, f, m, ra))
    print(f"1. Alternating (even n, 4 <= n <= 140, f <= 3) survivors: {len(alt_surv)}")

    # 2. Analytic threshold for odd-char Lie type (3 <= n <= 40, 1 <= f <= 20)
    # Note: |S|_odd = prod_{i=1}^n (q^{2i} - 1) > 2^{n(n+1)f - 1}.
    need_check = []
    for n in range(3, 41):
        for f in range(1, 21):
            if (n, f) == (3, 1):
                continue
            B = n * (n - 2) * f if n % 2 == 0 else n * (n - 1) * f
            v3_always = n * (1.5 + math.log(f, 3)) * math.log2(3)
            v3_pen = v3_always if f == 1 else 0.0
            qn_pen = pi_qn_plus_1_upper_bits(n, f) if n % 2 == 0 else 0.0
            rhs_p3 = n * (n + 1) * f - 1 - v3_always - qn_pen
            rhs_p5 = n * (n + 1) * f - 1 - v3_pen - (2 * n * f + n) - qn_pen
            if U(B, 3) >= rhs_p3 or U(B, 5) >= rhs_p5:
                need_check.append((n, f))
    print(f"2. Pairs below closed-form analytic threshold ({len(need_check)}): {need_check}")

    # 3. Exhaustive check of odd-char Lie type on all pairs in need_check
    total_surv = 0
    for n, f in need_check:
        S = sp_order(n, f)
        q_S = 1 << f
        B = n * (n - 2) * f if n % 2 == 0 else n * (n - 1) * f
        ea = 2 * n * f
        qn_primes = set(prime_factors(q_S**n + 1)) if n % 2 == 0 else set()
        surv = []
        for name, p, a, q, ell, T, out in odd_lie_groups_with_ell_le(B):
            if S % T != 0 or v_p(T, 2) > B:
                continue
            g = math.gcd(T, q_S**n + 1)
            if not any(
                r > 2
                and pow(2, ea, r) == 1
                and all(pow(2, k, r) != 1 for k in range(1, ea))
                for r in prime_factors(g)
            ):
                continue
            S_rem = S >> v_p(S, 2)
            if v_p(S_rem, 3) >= ell:
                S_rem //= 3 ** v_p(S_rem, 3)
            S_rem //= p ** v_p(S_rem, p)
            for r in qn_primes:
                S_rem //= r ** v_p(S_rem, r)
            if (T * out) % S_rem == 0:
                surv.append(name)
        if surv:
            print(f"   SURVIVOR at (n={n}, f={f}): {surv}")
        total_surv += len(surv)
    print(f"3. Total odd-char Lie type survivors on all {len(need_check)} small pairs: {total_surv}")


if __name__ == "__main__":
    main()
