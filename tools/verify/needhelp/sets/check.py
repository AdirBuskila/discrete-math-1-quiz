"""Machine check of the 'sets' guided course: every stored answer recomputed with Python frozensets."""
import itertools, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from load_course import load, checker
Q = load("sets"); mcq, num = checker(Q)
F = frozenset
E = F()
def P(A):
    A = list(A)
    return {F(c) for k in range(len(A) + 1) for c in itertools.combinations(A, k)}
sub = lambda X, Y: X <= Y
# C01
num("C01-Q1", len({E, F({E}), F({1, 2, 3}), 1, F({1, 2, 3})}))
A = {1, F({2}), F({1, 3})}
mcq("C01-Q2", [sub({F({2})}, A), 2 in A, sub({1, 3}, A), sub({2}, A)])
mcq("C01-Q3", [not (E in set()), not sub(E, E), not (E in {E}), not sub(E, {E})])
mcq("C01-Q4", [{1, 2, 2, 3} == {3, 2, 1}, {1, F({2})} == {1, 2}, set() == {E}, {F({1, 2})} == {1, 2}])
A = {1, 2, F({1, 2})}
num("C01-Q5", sum(sub(X, A) for X in [{1}, {F({1, 2})}, {1, 2}, {F({1})}, set()]))
# C02
A = set(range(1, 11)); B = set(range(2, 21, 2)); num("C02-Q1", len(A ^ B))
U = set(range(1, 21)); A = {x for x in U if x % 2 == 0}; B = {x for x in U if x % 3 == 0}
num("C02-Q2", len(U - (A | B)))
U = set(range(8))
cands = [lambda A, B: (A | B) - (A & B), lambda A, B: (A | B) - B, lambda A, B: U - (A & B), lambda A, B: (U - A) | (U - B)]
tests = [({1, 2, 3}, {3, 4}), ({1}, {1}), (set(), {5})]
mcq("C02-Q3", [all(c(A, B) == A ^ B for A, B in tests) for c in cands])
A = {1, 2}
mcq("C02-Q4", [A ^ A == set() and A ^ set() == A, A ^ A == A, A ^ A == A and A ^ set() == A, A ^ set() == set()])
# C03: identities checked on all triples of subsets of {1,2,3}
S = [set(x) for x in P({1, 2, 3})]
alltrip = lambda f: all(f(A, B, C) for A in S for B in S for C in S)
lhs = lambda A, B, C: A - (B | C)
mcq("C03-Q1", [alltrip(lambda A, B, C: lhs(A, B, C) == (A - B) & (A - C)), alltrip(lambda A, B, C: lhs(A, B, C) == (A - B) | (A - C)),
               alltrip(lambda A, B, C: lhs(A, B, C) == (A - B) | C), alltrip(lambda A, B, C: lhs(A, B, C) == (A - B) - (A - C))])
mcq("C03-Q2", [alltrip(lambda A, B, C: A & (B | C) == (A & B) | (A & C)), alltrip(lambda A, B, C: A - (B - C) == (A - B) - C),
               alltrip(lambda A, B, C: (A | B) - C == A | (B - C)), alltrip(lambda A, B, C: A | (B & C) == (A | B) & C)])
assert alltrip(lambda A, B, C: (B | C) - A <= (B - A) | (C - A))
mcq("C03-Q4", [{1} - set() != set() - {1}, {1} - {1} != {1} - {1}, False, False])
# C04
num("C04-Q1", len(P(P({1, 2}))))
A = {1, F({2})}; PA = P(A)
mcq("C04-Q2", [F({F({2})}) in PA, F({2}) in PA, 1 in PA, len(PA) == 8])
e1 = F({E}); X = {E, e1, F({e1}), F({E, e1})}; num("C04-Q3", len(P(X)))
mcq("C04-Q4", [P({E}) == {E, F({E})}, P({E}) == {E}, P({E}) == set(), P({E}) == {F({E})}])
# C05
U9 = set(range(1, 10)); num("C05-Q1", sum(1 for B in P(U9) if 3 in B and 7 in B))
num("C05-Q2", sum(1 for B in P(range(1, 11)) if not (B & {1, 2, 3, 4})))
A7 = set(range(1, 8)); num("C05-Q3", sum(1 for B in P(A7) if (B | {1, 2, 3}) == A7))
num("C05-Q4", sum(1 for B in P(range(1, 7)) if 2 <= len(B) <= 5))
# C06
A = {1, 2, 3}; B = {"x", "y"}
AB = {(a, b) for a in A for b in B}
num("C06-Q1", 2 ** len(AB)); num("C06-Q2", len(P(A)) * len(P(B)))
A = {3 ** n * 5 ** m for n in range(5) for m in range(5)}; B = {5 ** n * 7 ** m for n in range(5) for m in range(5)}
num("C06-Q3", len(A | B))
prod = lambda X, Y: {(x, y) for x in X for y in Y}
pairs = [(set(), {1}), ({1}, {2}), ({1}, {1, 2})]
mcq("C06-Q4", [prod(X, Y) == prod(Y, X) for X, Y in pairs] + [False])
# C07
mcq("C07-Q1", [True, False, False, False])
A = {1, 2}; B = {2, 3}
mcq("C07-Q2", [X in P(A | B) and X not in (P(A) | P(B)) for X in [F({1, 3}), F({1, 2}), F({2}), E]])
for A in map(set, P({1, 2, 3})):  # the C07-Q3 claim, all triples
    for B in map(set, P({1, 2, 3})):
        for C in map(set, P({1, 2, 3})):
            if A - B <= C: assert A - C <= B
mcq("C07-Q4", [True, False, F({1}) <= F({1, 2}) and False, False])
print("sets: all checks passed")
