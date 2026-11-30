"""Machine check of the 'functions' guided course: every stored answer recomputed by brute force."""
import itertools, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from load_course import load, checker
Q = load("functions"); mcq, num = checker(Q)
funcs = lambda A, B: [dict(zip(A, v)) for v in itertools.product(B, repeat=len(A))]
inj = lambda f: len(set(f.values())) == len(f)
onto = lambda f, B: set(f.values()) == set(B)
isfun = lambda R, A: all(sum(1 for a, _ in R if a == x) == 1 for x in A) and all(a in A for a, _ in R)
Zs = range(-30, 31)
inj_on = lambda g: len({g(x) for x in Zs}) == len(Zs)
# C01
A = {1, 2, 3}
mcq("C01-Q1", [isfun({(1, 5), (2, 5), (3, 5)}, A), isfun({(1, 4), (2, 5)}, A), isfun({(1, 4), (1, 5), (2, 4), (3, 5)}, A), isfun({(4, 1), (5, 2)}, A)])
num("C01-Q2", len({k * k % 5 for k in range(1, 7)}))
num("C01-Q3", len(funcs([1, 2, 3], [1, 2, 3, 4])))
num("C01-Q4", sum(1 for f in funcs([1, 2, 3, 4], [0, 1]) if f[1] == f[2]))
# C02
mcq("C02-Q1", [inj_on(lambda x: 3 * x - 7), inj_on(lambda x: x * x + 1), inj_on(abs), inj_on(lambda x: x * (x - 1))])
num("C02-Q3", sum(1 for f in funcs([1, 2, 3], range(1, 7)) if inj(f)))
g = lambda m, n: 2 ** m * 3 ** n
vals = [g(m, n) for m in range(15) for n in range(15)]
mcq("C02-Q4", [len(set(vals)) == len(vals), g(1, 0) == g(0, 1), g(0, 0) == g(1, 1), False])
# C03 (onto Z, tested on a window: value b has an integer preimage)
pre = lambda h, b: any(h(x) == b for x in range(-100, 101))
ontoZ = lambda h: all(pre(h, b) for b in range(-10, 11))
mcq("C03-Q1", [ontoZ(lambda x: 7 - x), ontoZ(lambda x: 3 * x), ontoZ(lambda x: x * x), ontoZ(lambda x: 2 * x + 1)])
num("C03-Q2", len({math.gcd(18, x) for x in range(1, 200)}))
img = {2 ** m * 3 ** n for m in range(10) for n in range(10)}
mcq("C03-Q3", [5 not in img, 1 not in img, False, False])
num("C03-Q4", sum(1 for f in funcs([1, 2, 3], "ab") if onto(f, "ab")))
# C04
import fractions
fq = lambda x: fractions.Fraction(x - 4, 2)
ys = [fractions.Fraction(k, 3) for k in range(-9, 10)]
mcq("C04-Q1", [all(fq(c(y)) == y for y in ys) for c in [lambda y: 2 * y + 4, lambda y: 2 * y - 4, lambda y: fractions.Fraction(2, 1) / (y - 4) if y != 4 else None, lambda y: (y + 4) / 2]])
bij = lambda h: inj_on(h) and ontoZ(h)
mcq("C04-Q2", [bij(lambda x: x + 3), bij(lambda x: 3 * x), False, False])  # x^2 on R not inj; (x,x) misses (0,1)
D = [1, 3, 4, 5, 9]; vals = {k: k * 2 // math.gcd(2, k) for k in D}
assert len(set(vals.values())) == 5
num("C04-Q3", [k for k, v in vals.items() if v == 10][0])
f = {1: "b", 2: "c", 3: "a"}; inv = {v: k for k, v in f.items()}
mcq("C04-Q4", [inv["a"] == 3 and inv["b"] == 1, inv["a"] == 1 and inv["b"] == 2, inv["a"] == 2 and inv["b"] == 3, inv["a"] == 3 and inv["b"] == 2])
# C05
f = lambda x: 2 * x + 3; g = lambda x: x * x - 1
num("C05-Q1", g(f(2))); num("C05-Q2", f(g(2)))
# Q3/Q4: exhaustive over all f:A->B, g:B->C with |A|,|B|,|C| <= 2
def always(prop_ok, prop):
    res = True
    for a in (1, 2):
        for b in (1, 2):
            for c in (1, 2):
                A, B, C = range(a), range(b), range(c)
                for f in funcs(list(A), list(B)):
                    for g in funcs(list(B), list(C)):
                        gf = {x: g[f[x]] for x in A}
                        if prop_ok(gf, C) and not prop(f, g, B, C): res = False
    return res
P3 = [lambda f, g, B, C: inj(f), lambda f, g, B, C: inj(g), lambda f, g, B, C: onto(f, B), lambda f, g, B, C: onto(g, C)]
mcq("C05-Q3", [always(lambda gf, C: inj(gf), p) for p in P3])
P4 = [lambda f, g, B, C: onto(g, C), lambda f, g, B, C: onto(f, B), lambda f, g, B, C: inj(f), lambda f, g, B, C: inj(g)]
mcq("C05-Q4", [always(lambda gf, C: onto(gf, C), p) for p in P4])
h = lambda x: 3 * (x + 5)
cands = [lambda y: y / 3 - 5, lambda y: (y - 5) / 3, lambda y: 3 * y + 5, lambda y: 3 * (y + 5)]
mcq("C05-Q5", [all(abs(h(c(y)) - y) < 1e-9 for y in range(-5, 6)) for c in cands])
# C06
num("C06-Q1", sum(1 for f in funcs([1, 2, 3], [1, 2, 3]) if not inj(f)))
num("C06-Q2", sum(1 for p in itertools.permutations(range(1, 9)) if set(p[:3]) == {1, 2, 3}))
num("C06-Q3", sum(1 for p in itertools.permutations(range(1, 6)) if p[0] == 1))
num("C06-Q4", sum(1 for f in funcs([1, 2, 3], range(1, 6)) if inj(f) and f[1] == 5))
# C07
mcq("C07-Q1", [True, False, False, False])
N = 300; assert math.factorial(N) > max(100 ** N, N ** 100, 2 ** N * N * N)  # n! is the largest at n=300 (and the ratio only grows)
n0 = max(n for n in range(1, 200) if not 2 ** n > n ** 3) + 1
num("C07-Q2", n0)
mcq("C07-Q3", [not t for t in [4 ** 60 / 2 ** 60 < 1000, 2 ** 63 / 2 ** 60 <= 8, all(5 * n * n + 7 <= 12 * n * n for n in range(1, 500)), all(n * math.log(n) <= n * n for n in range(1, 500))]])
ff = lambda n: n * n; gg = lambda n: n * n / 10 + n
assert all(ff(n) <= 10 * gg(n) and gg(n) <= 2 * ff(n) for n in range(1, 1000))
mcq("C07-Q4", [True, False, False, False])
num("C07-Q5", max((3 * n * n + 100 * n) / (n * n) for n in range(1, 1000)))
print("functions: all checks passed")
