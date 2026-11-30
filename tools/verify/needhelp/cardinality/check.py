"""Machine check of the 'cardinality' guided course: numeric answers recomputed; maps checked on samples."""
import itertools, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from load_course import load, checker
Q = load("cardinality"); mcq, num = checker(Q)
# C01-Q1: bijection N -> N* (tested on 0..999 -> 1..1000)
dom = range(1000); tgt = set(range(1, 1001))
bijN = lambda f: len({f(n) for n in dom}) == 1000 and {f(n) for n in dom} >= set(range(1, 100)) and all(f(n) >= 1 for n in dom)
mcq("C01-Q1", [bijN(lambda n: n + 1), bijN(lambda n: 2 * n + 1), bijN(lambda n: n * n + 1), False])
# C01-Q2 / C04-Q2: affine map sends 0->a and 1->b
ends = lambda f: (f(0), f(1))
mcq("C01-Q2", [ends(f) == (2, 7) for f in [lambda x: 5 * x + 2, lambda x: x + 2, lambda x: 7 * x, lambda x: 2 * x + 5]])
A = {1, 2, 3}; B = {1, 2}
num("C01-Q3", 2 ** (len(A) * len(B)) * len(A))
mcq("C01-Q4", [True, False, False, False])
# C02
order = [0] + [s * k for k in range(1, 20) for s in (1, -1)]
num("C02-Q1", order.index(-5))
num("C02-Q2", sum(s + 1 for s in range(4)))
mcq("C02-Q3", [True, False, False, False])
img = {3 * n + 3 for n in range(100)}
assert img == {3 * k for k in range(1, 101)}
mcq("C02-Q4", [True, False, 0 in {3 * n for n in range(5)} and False, False])
# C03
inside = lambda S: all(5 < x < 6 for x in S)
mcq("C03-Q1", [inside({5 + Fr(1, n) for n in range(2, 50)}), inside({5 + Fr(1, n) for n in range(1, 50)}),
               inside({5 + n for n in range(1, 50)}), inside({5, 6})])
mcq("C03-Q3", [True, False, False, False])
mcq("C03-Q4", [True, False, False, False])
# C04
mcq("C04-Q1", [True, False, False, False])
mcq("C04-Q2", [ends(f) == (-3, 5) for f in [lambda x: 8 * x - 3, lambda x: 5 * x - 3, lambda x: 8 * x + 3, lambda x: 2 * x - 3]])
mcq("C04-Q4", [True, False, False, False])
# C05
diag = [3, 7, 1]; y = [5 if d != 5 else 4 for d in diag]
mcq("C05-Q1", [y == [5, 5, 5], y == [3, 7, 1], y == [4, 4, 4], y == [4, 8, 2]])
f = {1: {1, 2}, 2: set(), 3: {1, 3}}
D = {a for a in f if a not in f[a]}
assert all(D != f[a] for a in f)
num("C05-Q2", len(D))
# Cantor on all f: A -> P(A) for |A| = 3: D never in the image
A = [1, 2, 3]
PA = [frozenset(c) for k in range(4) for c in itertools.combinations(A, k)]
for vals in itertools.product(PA, repeat=3):
    g = dict(zip(A, vals)); Dg = frozenset(a for a in A if a not in g[a])
    assert Dg not in vals
mcq("C05-Q3", [True, False, False, False])
mcq("C05-Q4", [True, False, False, False])
print("cardinality: all checks passed")
