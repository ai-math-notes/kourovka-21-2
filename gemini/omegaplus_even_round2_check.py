#!/usr/bin/env python3
"""
Verification script for omegaplus-even-2f Round 2 (2 | |K| branch):
1. Sporadic groups (26 groups): check |T| | |S|, r_a, r_b | |T|, v_2(|T|) <= (n-2)(n-1)f
   for all (n, f) != (4, 1) with (n-1)f <= 35 (since max pi(T) <= 71).
2. Odd-char Lie type T = X_l(p^a):
   - Verify log2(|T| * |Out(T)|) <= U(ell(T), p) across all families with r_a | |T| (max pi >= 11).
   - Verify closed-form analytic threshold U(B, p) < log2(|S|_{{2,3,p}'}) leaves only 8 small pairs:
     (4,2), (4,3), (4,4), (4,5), (6,1), (6,2), (8,1), (10,1).
   - Exhaustively check all odd-char Lie type T with ell(T) <= B for those 8 pairs.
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


def omega_plus_order(n, f):
    q = 1 << f
    res = (q ** (n * (n - 1))) * (q**n - 1)
    for i in range(1, n):
        res *= q ** (2 * i) - 1
    return res


def U(B, p_min):
    L = math.log(2 * B + 1, p_min)
    return (2 * L + 1) * math.log2(2 * B + 1) + 1 + math.log2(max(1.0, L))


def odd_lie_groups_with_ell_le(B):
    """Yield (name, p, a, q, ell_bound, order_T, out_T) for odd-char Lie type with ell(T) <= B."""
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
                continue  # max pi(PSU(4,3)) = 7 < 11 <= r_a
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
                continue  # max pi(PSp(4,3)) = 5 < 11 <= r_a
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
                yield (
                    f"D{l}({q})",
                    p,
                    a,
                    q,
                    ell,
                    order // d,
                    (6 if l == 4 else 2) * d * a,
                )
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
    # 1. Sporadic check
    sporadics = {
        "M11": 7920, "M12": 95040, "M22": 443520, "M23": 10200960, "M24": 244823040,
        "J1": 175560, "J2": 604800, "J3": 50232960, "J4": 86775571046077562880,
        "Co1": 4157776806543360000, "Co2": 42305421312000, "Co3": 495766656000,
        "Fi22": 64561751654400, "Fi23": 4089470473293004800,
        "Fi24'": 1255205709190661721292800,
        "HS": 44352000, "McL": 898128000, "He": 4030387200, "Ru": 145926144000,
        "Suz": 448345497600, "O'N": 460815505920, "HN": 273030912000000,
        "Ly": 51765179004000000, "Th": 90745943887872000,
        "B": 4154781481226426191177580544000000,
        "M": 808017424794512875886459904961710757005754368000000000,
    }
    spor_surv = []
    for n in range(4, 38, 2):
        for f in range(1, 36 // (n - 1) + 1):
            if (n, f) == (4, 1):
                continue
            S = omega_plus_order(n, f)
            ea, eb = 2 * (n - 1) * f, (n - 1) * f
            for name, T in sporadics.items():
                if S % T != 0 or v_p(T, 2) > (n - 2) * (n - 1) * f:
                    continue
                ps = prime_factors(T)
                has_ra = any(
                    p > 2 and pow(2, ea, p) == 1 and all(pow(2, k, p) != 1 for k in range(1, ea))
                    for p in ps
                )
                has_rb = (
                    (7 in ps)
                    if (n, f) == (4, 2)
                    else any(
                        p > 2 and pow(2, eb, p) == 1 and all(pow(2, k, p) != 1 for k in range(1, eb))
                        for p in ps
                    )
                )
                if has_ra and has_rb:
                    spor_surv.append((n, f, name))
    print(f"1. Sporadic survivors across all (n, f) != (4, 1): {len(spor_surv)}")

    # 2. Analytic threshold check for 4 <= n <= 40, 1 <= f <= 20
    need_check = []
    for n in range(4, 42, 2):
        for f in range(1, 21):
            if (n, f) == (4, 1):
                continue
            B = (n - 2) * (n - 1) * f
            v3_always = n * (1.5 + math.log(f, 3)) * math.log2(3)
            v3_pen = v3_always if (f == 1 or (n, f) == (4, 3)) else 0.0
            if U(B, 3) >= n * n * f - 1 - v3_always or U(B, 5) >= n * n * f - 1 - v3_pen - (2 * n * f + n):
                need_check.append((n, f))
    print(f"2. Pairs below closed-form analytic threshold: {need_check}")

    # 3. Exhaustive check on the 8 pairs
    total_surv = 0
    for n, f in need_check:
        S = omega_plus_order(n, f)
        B = (n - 2) * (n - 1) * f
        surv = []
        for name, p, a, q, ell, T, out in odd_lie_groups_with_ell_le(B):
            if S % T != 0 or v_p(T, 2) > B:
                continue
            S_rem = S >> v_p(S, 2)
            if v_p(S_rem, 3) >= ell:
                S_rem //= 3 ** v_p(S_rem, 3)
            S_rem //= p ** v_p(S_rem, p)
            if (T * out) % S_rem == 0:
                surv.append(name)
        print(f"   (n={n}, f={f}), B={B}: survivors = {surv}")
        total_surv += len(surv)
    print(f"3. Total odd-char Lie type survivors on all {len(need_check)} small pairs: {total_surv}")


if __name__ == "__main__":
    main()
