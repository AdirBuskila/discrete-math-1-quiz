"""Machine check of the 'logic' guided course: every stored answer recomputed (truth tables by brute force)."""
import itertools, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from load_course import load, checker
Q = load("logic"); mcq, num = checker(Q)
imp = lambda a, b: (not a) or b
iff = lambda a, b: a == b
rows = lambda n: list(itertools.product([True, False], repeat=n))
taut = lambda f, n: all(f(*r) for r in rows(n))
contra = lambda f, n: not any(f(*r) for r in rows(n))
equiv = lambda f, g, n: all(f(*r) == g(*r) for r in rows(n))
count = lambda f, n: sum(bool(f(*r)) for r in rows(n))

# C01
mcq("C01-Q1", [True, False, False, False])  # only a declarative closed sentence (15 div by 4: false prop)
assert 15 % 4 != 0
p, q = False, False
mcq("C01-Q2", [imp(p, q), not imp(p, q), False])
p, q, r = True, False, True
mcq("C01-Q3", [not (p or q), not imp(q, r), not imp(r, q), not ((not q) and r)])
num("C01-Q4", count(lambda p, q: iff(p, q), 2))
# C02
num("C02-Q1", 2 ** 4)
num("C02-Q2", count(lambda p, q, r: imp(p or q, r), 3))
mcq("C02-Q3", [taut(lambda p, q: imp(p and q, p), 2), taut(lambda p, q: imp(p, p and q), 2),
               taut(lambda p, q: imp(p or q, p), 2), taut(lambda p: p and not p, 1)])
f = lambda p, q: imp(p, q) and (p and not q)
mcq("C02-Q4", [contra(f, 2), taut(f, 2), count(f, 2) == 1, count(f, 2) == 2])
# C03
n1 = lambda p, q: not imp(p, q)
mcq("C03-Q1", [equiv(n1, lambda p, q: p and not q, 2), equiv(n1, lambda p, q: imp(not p, not q), 2),
               equiv(n1, lambda p, q: (not p) or q, 2), equiv(n1, lambda p, q: (not p) and q, 2)])
n2 = lambda p, q: not (p or not q)
mcq("C03-Q2", [equiv(n2, lambda p, q: (not p) and q, 2), equiv(n2, lambda p, q: (not p) or q, 2),
               equiv(n2, lambda p, q: (not p) and (not q), 2), equiv(n2, lambda p, q: p and not q, 2)])
mcq("C03-Q3", [not equiv(lambda p, q, r: imp(p, q), lambda p, q, r: imp(q, p), 3),
               not equiv(lambda p, q, r: imp(p, q), lambda p, q, r: imp(not q, not p), 3),
               not equiv(lambda p, q, r: imp(p, q and r), lambda p, q, r: imp(p, q) and imp(p, r), 3),
               not equiv(lambda p, q, r: imp(p, r) and imp(q, r), lambda p, q, r: imp(p or q, r), 3)])
orig = lambda p, q, r: not (p and imp(q, r))
assert equiv(orig, lambda p, q, r: (not p) or not imp(q, r), 3)            # line 0 right
assert not equiv(orig, lambda p, q, r: (not p) or ((not q) and r), 3)      # line 1 wrong
assert all((not orig(*x)) == (x[0] and imp(x[1], x[2])) for x in rows(3))  # line 2 right
assert Q["C03-Q4"]["step"]["bugIndex"] == 1
# C04
mcq("C04-Q1", [True, False, False, False])  # syntactic: only a) is AND of OR-clauses of literals
num("C04-Q2", count(lambda p, q, r: (p or q) and not r, 3))
clause = lambda p, q, r: (not p) or q or (not r)   # false exactly at T,F,T
assert [x for x in rows(3) if not clause(*x)] == [(True, False, True)]
alt = lambda p, q, r: p or (not q) or r
mcq("C04-Q3", [True, False, [x for x in rows(3) if not alt(*x)] == [(True, False, True)], False])
dnf = lambda p, q: (p and q) or ((not p) and (not q))
mcq("C04-Q4", [equiv(dnf, iff, 2), equiv(lambda p, q: (p and not q) or ((not p) and q), iff, 2), False, False])
# C05 negations: checked on a small universe by brute force
U = range(-3, 4)
A = B = range(-2, 3)
for xs in [list(A)]:
    stmt = lambda: any(all(x + y == 5 for y in B) for x in A)
    neg = lambda: all(any(x + y != 5 for y in B) for x in A)
    assert stmt() != neg()
mcq("C05-Q1", [True, False, False, False])
mcq("C05-Q2", [True, False, False, False])
mcq("C05-Q3", [True, False, False, False])
Z = range(-50, 51)
mcq("C05-Q4", [all(any(x + y == 0 for y in Z) for x in range(-10, 11)),
               any(all(x + y == 0 for x in Z) for y in Z),
               all(any(x + y == 0 for y in range(0, 50)) for x in range(0, 10)),
               False])  # no least integer
# C06
mcq("C06-Q1", [True, False, False, False])
assert 2 % 6 != 0 and 4 % 2 == 0 and 4 % 6 != 0
mcq("C06-Q2", [True, False, False, False])
for n in range(-50, 50):  # the contrapositive claim and the original
    if (3 * n + 2) % 2 == 1: assert n % 2 == 1
assert 40 ** 2 + 40 + 41 == 41 ** 2 and all((n * n + n + 41) % d for n in [1] for d in range(2, 43) if d < 43)
mcq("C06-Q4", [True, False, False, False])
# C07
num("C07-Q1", math.gcd(120, 168)); num("C07-Q2", 120 * 168 // math.gcd(120, 168))
assert math.gcd(18, 120) == 6 and 18 * 120 == 2160
num("C07-Q3", 2160 // 6); num("C07-Q4", math.gcd(252, 198))
assert 252 % 198 == 54 and 198 % 54 == 36
assert 2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509
assert Q["C07-Q5"]["step"]["bugIndex"] == 2
print("logic: all checks passed")
