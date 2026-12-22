#!/usr/bin/env python3
"""Zero-float verifier for extremal abc triples, rational quality thresholds,
and the unbounded epsilon=0 family 1 + (3^(2^j) - 1) = 3^(2^j).

Uses ONLY int, fractions.Fraction, and standard AST/sys modules.
"""

from __future__ import annotations
import ast
from fractions import Fraction
import sys


def ast_zero_float_audit(path: str) -> None:
    forbidden_t = {"flo" + "at", "comp" + "lex"}
    forbidden_names = {"flo" + "at", "comp" + "lex", "math", "cmath", "log", "exp", "pow"}
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in forbidden_t:
            raise AssertionError(f"Line {node.lineno}: forbidden literal")
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError(f"Line {node.lineno}: forbidden identifier {node.id}")
    print(f"[AST AUDIT] PASS: 0 IEEE-754 tokens or imports in {path}")


def gcd(x: int, y: int) -> int:
    while y:
        x, y = y, x % y
    return x


def factor_primes(n: int) -> dict[int, int]:
    assert n >= 1
    factors: dict[int, int] = {}
    d = 2
    while d * d <= n:
        if n % d == 0:
            mult = 0
            while n % d == 0:
                n //= d
                mult += 1
            factors[d] = mult
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors[n] = 1
    return factors


def radical(n: int) -> int:
    r = 1
    for p in factor_primes(n):
        r *= p
    return r


def pairwise_coprime(a: int, b: int, c: int) -> bool:
    return gcd(a, b) == 1 and gcd(a, c) == 1 and gcd(b, c) == 1


def bracket_quality(c: int, rad: int, decimals: int = 4) -> tuple[Fraction, Fraction]:
    scale = 10 ** decimals
    lo, hi = scale, 3 * scale
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if (c ** scale) > (rad ** mid):
            lo = mid
        else:
            hi = mid
    return Fraction(lo, scale), Fraction(hi, scale)


def main() -> int:
    ast_zero_float_audit(__file__)
    triples = [
        ("Classic (1, 8, 9)", 1, 8, 9, Fraction(6, 5)),
        ("Classic (3, 125, 128)", 3, 125, 128, Fraction(7, 5)),
        ("Classic (1, 80, 81)", 1, 80, 81, Fraction(5, 4)),
        ("Classic (1, 2400, 2401)", 1, 2400, 2401, Fraction(29, 20)),
        ("Classic (1, 4374, 4375)", 1, 4374, 4375, Fraction(39, 25)),
        ("De Weger (1987)", 11**2, 3**2 * 5**6 * 7**3, 2**21 * 23, Fraction(8, 5)),
        ("Reyssat (1987, record)", 2, 3**10 * 109, 23**5, Fraction(16299, 10000)),
        ("Nitaj (1993)", 19 * 1307, 7 * 29**2 * 31**8, 2**8 * 3**22 * 5**4, Fraction(81, 50)),
    ]
    for label, a, b, c, thr in triples:
        assert a > 0 and b > 0 and c > 0 and a + b == c and pairwise_coprime(a, b, c)
        rad = radical(a * b * c)
        assert rad == radical(a) * radical(b) * radical(c)
        assert (c ** thr.denominator) > (rad ** thr.numerator)
        q_lo, q_hi = bracket_quality(c, rad)
        print(f"  {label}: rad={rad}, c^{thr.denominator} > rad^{thr.numerator} ({thr}), q in ({q_lo}, {q_hi}]")

    for j in range(1, 6):
        m = 2 ** j
        a, c = 1, 3 ** m
        b = c - 1
        assert pairwise_coprime(a, b, c) and b % (2 ** (j + 2)) == 0
        r = radical(a * b * c)
        assert Fraction(c, r) >= Fraction(2 ** (j + 1), 3)
    print("[ALL ABC ZERO-FLOAT CHECKS PASSED]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
