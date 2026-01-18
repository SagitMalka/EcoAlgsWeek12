import itertools

blood = ["O", "A", "B", "AB"]
compat = {
    "O": set(blood),
    "A": {"A", "AB"},
    "B": {"B", "AB"},
    "AB": {"AB"},
}
def ok(donor, recipient):
    return recipient in compat[donor]

def can_save_all_pairwise(P, D):
    direct = [ok(D[i], P[i]) for i in range(3)]
    if all(direct):
        return True
    for i, j in [(0,1),(0,2),(1,2)]:
        k = 3 - i - j
        if direct[k] and ok(D[i], P[j]) and ok(D[j], P[i]):
            return True
    return False

def has_3cycle(P, D):
    return ((ok(D[0],P[1]) and ok(D[1],P[2]) and ok(D[2],P[0])) or
            (ok(D[0],P[2]) and ok(D[2],P[1]) and ok(D[1],P[0])))

N = 0
pairwise_all = 0
with3_all = 0

for P1,D1,P2,D2,P3,D3 in itertools.product(blood, repeat=6):
    P = [P1,P2,P3]
    D = [D1,D2,D3]
    N += 1
    pw = can_save_all_pairwise(P,D)
    if pw: pairwise_all += 1
    if pw or has_3cycle(P,D): with3_all += 1

print("P(all3, pairwise only) =", pairwise_all, "/", N, " =", pairwise_all/N)
print("P(all3, allow 3-cycle) =", with3_all, "/", N, " =", with3_all/N)
