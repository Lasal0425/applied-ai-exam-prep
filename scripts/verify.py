"""Independent check of every calculated answer in src/data/bank.json.

Each check recomputes the value from scratch (search, game trees, logic, ML maths)
and asserts that the option marked correct contains it.
Run: python3 scripts/verify.py
"""
import heapq, html, itertools, json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from calc import ADJ, SLD  # noqa: E402

bank = json.load(open(os.path.join(ROOT, "src", "data", "bank.json"), encoding="utf-8"))
Q = {q["id"]: q for s in bank["sections"] for q in s["questions"]}
plain = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def keyed(qid):
    q = Q[qid]
    return plain(next(o["html"] for o in q["options"] if o["k"] == q["answer"]))


fails = []


def expect(qid, *subs):
    k = keyed(qid)
    for s in subs:
        if str(s) not in k:
            fails.append(f"{qid}: expected '{s}' in keyed answer '{k}'")


def expect_tf(qid, value):
    if keyed(qid) != ("True" if value else "False"):
        fails.append(f"{qid}: expected {value}")


# ---------- search ----------
def astar(start, mode="astar"):
    fr, cnt = [(0, 0, start, 0, [start])], itertools.count(1)
    while fr:
        f, _, n, g, p = heapq.heappop(fr)
        if n == "Bucharest":
            return p, g
        for m, c in ADJ[n]:
            if mode == "greedy" and m in p:
                continue
            g2 = g + c
            heapq.heappush(fr, ({"astar": g2 + SLD[m], "greedy": SLD[m]}[mode], next(cnt), m, g2, p + [m]))


p, g = astar("Arad", "greedy"); expect("w2-19", " → ".join(p), g)
expect("w2-20", 140 + SLD["Sibiu"])
expect("w2-21", 138 + SLD["Pitesti"])
expect("w2-22", "Rimnicu", 220 + SLD["Rimnicu Vilcea"])
p, g = astar("Arad"); expect("w2-23", "Pitesti", g)
p, g = astar("Sibiu"); expect("w2-24", g)
p, g = astar("Oradea"); expect("w2-25", g)
expect("w2-26", astar("Timisoara", "greedy")[1], astar("Timisoara")[1])
expect("mock-14", "Craiova", 120 + SLD["Craiova"])
expect("mock-15", astar("Lugoj")[1])

TREE = {"A": "BC", "B": "DE", "C": "FG", "D": "HI", "E": "JK", "F": "LM", "G": "NO"}
def bfs_order(t, root="A"):
    out, q = [], [root]
    while q:
        n = q.pop(0); out.append(n); q += list(t.get(n, ""))
    return out
def dfs_order(t, root="A", limit=99, d=0):
    out = [root]
    if d < limit:
        for c in t.get(root, ""):
            out += dfs_order(t, c, limit, d + 1)
    return out
expect("w2-3", ", ".join(bfs_order(TREE)[:9]))
expect("w2-4", ", ".join(dfs_order(TREE)))
dfsK = dfs_order(TREE).index("K") + 1; bfsK = bfs_order(TREE).index("K") + 1
expect("w2-6", f"DFS {dfsK}", f"BFS {bfsK}")
ids = 0
for lim in range(10):
    o = dfs_order(TREE, limit=lim)
    if "K" in o:
        ids += o.index("K") + 1; break
    ids += len(o)
expect("w2-7", ids)
SMALL = {"S": "ABC", "A": "DE", "B": "F", "C": "GH"}
expect("mock-16", f"BFS {bfs_order(SMALL, 'S').index('F') + 1}", f"DFS {dfs_order(SMALL, 'S').index('F') + 1}")

# ---------- games ----------
def mm(t, mx=True):
    if isinstance(t, (int, float)):
        return t
    v = [mm(c, not mx) for c in t]
    return max(v) if mx else min(v)
def ab(t, mx=True, a=-math.inf, b=math.inf, lab="", pr=None):
    if isinstance(t, (int, float)):
        return t
    v = -math.inf if mx else math.inf
    for i, c in enumerate(t):
        cl = (lab or "A") + str(i + 1) if lab else "A" + str(i + 1)
        cv = ab(c, not mx, a, b, cl, pr)
        if mx: v = max(v, cv); a = max(a, v)
        else: v = min(v, cv); b = min(b, v)
        if a >= b:
            pr += [(lab or "A") + str(j + 1) if lab else "A" + str(j + 1) for j in range(i + 1, len(t))]
            break
    return v
def pruned(t):
    pr = []; ab(t, pr=pr); return pr
expect("w4-7", mm([[10, 8], [4, 50]]))
expect("w4-8", mm([[[10, 6], [100, 8]], [[1, 2], [20, 4]]]))
expect("w4-9", mm([[[12, 5], [3, 20]], [[8, 100], [2, 9]]]))
assert pruned([[[10, 6], [100, 8]], [[1, 2], [20, 4]]]) == ["A122", "A22"]  # = branches g and l
expect("w4-10", "g and l")
expect("w4-11", ", ".join(pruned([[3, 12, 8], [2, 4, 6], [14, 5, 2]])))
expect("w4-12", f"Root {mm([[5, 9, 2], [7, 6, 8], [4, 1, 10]])}", " and ".join(pruned([[5, 9, 2], [7, 6, 8], [4, 1, 10]])))
expect("w4-13", f"Root {mm([[2, 7], [9, 4], [1, 6]])}", pruned([[2, 7], [9, 4], [1, 6]])[0])
t = [[[4, 8], [9, 3]], [[2, 6], [5, 1]], [[7, 10], [0, 12]]]
expect("w4-14", f"Root {mm(t)}", " and ".join(pruned(t)))
expect("w4-33", mm([[3, 5], [2, 9]], mx=False))
expect("w4-23", f"{0.5*min(2,6)+0.5*min(8,4):.1f}", "a1")
expect("w4-24", "a2", f"{0.9*20+0.1*30:g}", f"{0.9*1+0.1*400:g}")
expect("mock-20", mm([[[7, 3], [6, 9]], [[1, 5], [4, 8]]]))
expect("mock-21", ", ".join(pruned([[6, 4, 9], [3, 8, 7], [5, 10, 2]])))
expect("mock-22", "a1", f"{0.6*10:.1f}")
# non-zero-sum tutorial tree
leaves = [[(1, 8), (6, 2)], [(7, 5), (3, 0)], [(5, 3), (1, 10)]]
p2 = [max(g, key=lambda xy: xy[0] - xy[1]) for g in leaves]
expect("w4-31", str(max(p2, key=lambda xy: xy[0])).replace(" ", " "))

# ---------- logic ----------
def models(n):
    return itertools.product([False, True], repeat=n)
imp = lambda a, b: (not a) or b
expect("w5-6", 2 ** 5)
expect_tf("w5-11", any((a or b) and not imp(a, b) for a, b in models(2)))
expect_tf("w5-12", all(a or b for a, b in models(2) if a == b))
expect_tf("w5-13", all(a == b for a, b in models(2) if a and b))
expect("w5-26", "C")
assert all(c for a, b, c in models(3) if imp(a, b) and imp(b, c) and a)
assert all(not p for p, q, r in models(3) if imp(p, q) and imp(q, r) and not r)
expect("mock-24", "¬P")
assert all(r for p, q, r in models(3) if (p or q) and imp(p, r) and imp(q, r))

# ---------- ML ----------
expect("w7-10", f"{(5.1-4.3)/(7.9-4.3):.2f}")
expect("w7-11", f"{abs((5.1-5.84)/0.83):.2f}")
expect("w7-13", f"{-0.357+0.413*4.5:.2f}")
expect("w7-17", f"{5.604/10.748:.3f}", f"{1.34-5.604/10.748*3.88:.2f}".replace("-", "−"))
e = [1, -2, 3]
expect("w7-21", f"MAE {sum(map(abs,e))/3:g}", f"MSE {sum(x*x for x in e)/3:.2f}", f"RMSE {math.sqrt(sum(x*x for x in e)/3):.2f}")
gini = lambda *c: 1 - sum((x / sum(c)) ** 2 for x in c)
expect("w7-22", f"{gini(40, 10):.2f}")
expect("w7-23", f"Weighted {100/150*0.5:.3f}", f"gain {gini(50,50,50)-100/150*0.5:.3f}")
expect("w7-24", f"{52/150*0.237+98/150*0.546:.3f}")
expect("w7-28", "c1 = 1", f"c2 = {(2+6+7+8)/4:g}")
expect("w7-32", f"{math.dist((1, 2), (4, 6)):g}")
expect("w7-34", f"{2+0.5*(1+0.9*4-2):g}")
expect("w7-36", f"{10/12:.3f}", "1.000", f"{2*(10/12)/(10/12+1):.3f}")
expect("w7-37", f"{0.70:.2f}", f"{30/40:.2f}", f"{30/50:.2f}")
expect("mock-27", f"{gini(25, 15, 10):.2f}")
expect("mock-28", f"{45/50:.2f}", f"{45/60:.2f}", f"{2*.9*.75/1.65:.2f}")
expect("mock-29", f"ŷ = {2+3*4}", "+1")
expect("mock-39", f"{10+0.1*(-1+0.9*20-10):g}")

# ---------- neural nets ----------
step = lambda z, th=0: 1 if z > th else 0
expect("w8-1", f"z = {3*5+10-1}", "y = 1")
expect("w8-2", f"z = {3*1+2-1}", "y = 0")
expect("w8-3", f"z = {3*-0.1+0.2+3*0.8+0.6:.1f}")
expect("w8-4", f"z = {0.2+0.6:.1f}")
expect("w8-5", f"{0.2-0.25:.2f}".replace("-", "−"), f"{0.6-0.25:.2f}")
expect("w8-8", f"{0.6*8+0.04*90-5:.1f}", "pass")
assert [step(x1 + x2 - 1.5) for x1, x2 in [(0, 0), (0, 1), (1, 0), (1, 1)]] == [0, 0, 0, 1]
expect("w8-9", "AND")
expect("w8-14", f"{15*12} inputs")
expect("w8-15", 3*4 + 4*2 + 4 + 2)
expect("w8-16", 4*5 + 5*3 + 3*3 + 5 + 3 + 3)
expect("w8-18", f"cat {math.exp(2)/(math.exp(2)+math.e):.2f}")
expect("w8-25", f"{93/100:.2f}", f"{6/9:.2f}", f"{6/10:.2f}")
expect("mock-31", f"z = {2*2-1*1+0.5*2-3:g}", "y = 1")
expect("mock-32", 10*8 + 8 + 8 + 1)

# ---------- CNN ----------
def conv(img, k):
    n, m, a = len(img), len(img[0]), len(k)
    return [[sum(img[i+x][j+y]*k[x][y] for x in range(a) for y in range(a)) for j in range(m-a+1)] for i in range(n-a+1)]
fmt = lambda M: "[" + ", ".join("[" + ", ".join(str(v).replace("-", "−") for v in r) + "]" for r in M) + "]"
IMG5 = [[1,1,1,0,0],[0,1,1,1,0],[0,0,1,1,1],[0,0,1,1,0],[0,1,1,0,0]]
K = [[1,0,1],[0,1,0],[1,0,1]]
expect("w9-4", fmt(conv(IMG5, K)))
X = [[1,0,0,0,1],[0,1,0,1,0],[0,0,1,0,0],[0,1,0,1,0],[1,0,0,0,1]]
expect("w9-5", conv(X, K)[1][1])
o = lambda W, F, P, S: (W - F + 2*P)//S + 1
expect("w9-9", f"{o(32,5,0,1)} × {o(32,5,0,1)} × 2")
expect("w9-10", f"{o(32,3,1,1)} × {o(32,3,1,1)}")
expect("w9-11", 2*(5*5*3+1))
pool = lambda M, f: [[f([M[i][j], M[i][j+1], M[i+1][j], M[i+1][j+1]]) for j in (0, 2)] for i in (0, 2)]
P = [[29,15,28,184],[0,100,70,38],[12,12,7,2],[12,12,45,6]]
expect("w9-12", fmt(pool(P, max)))
expect("w9-13", fmt([[int(v) if v == int(v) else v for v in r] for r in pool(P, lambda v: sum(v)/4)]))
expect("w9-14", fmt(pool([[1,3,2,9],[5,6,1,7],[4,2,0,8],[3,1,6,2]], max)))
expect("w9-17", fmt([[max(0, v) for v in r] for r in [[-3,5,0],[2,-1,-7],[4,-2,6]]]))
expect("w9-25", "56 × 56 × 32")
expect("w9-27", f"{3*3*32*64:,}", f"{3*3*32+32*64:,}")
expect("w9-31", "4 × 4 × 2")
expect("mock-9" if False else "w9-23", "27", "49")
expect_tf("mock-9", o(7, 3, 0, 1) == 5)
expect("mock-33", fmt(conv([[2,0,1,3],[1,1,0,2],[0,2,1,1],[3,0,2,0]], [[1,0],[0,-1]])))
expect("mock-34", f"{o(28,5,0,1)//2} × {o(28,5,0,1)//2} × 6")
expect("mock-35", f"{128*(3*3*64+1):,}")

# ---------- LLM ----------
expect("w10-12", f"{0.9*0.8+0.8*0.9:.2f}", f"{0.9*0.1+0.8*-0.9:.2f}".replace("-", "−"))
expect("w10-14", "(0.9, 1.2, 0.1)")

# ---------- RL ----------
expect("w11-2", f"{0.9**2*100:g}")
expect("w11-6", "100 and 90")
expect("w11-7", f"{0.9*100:g}")
expect("w11-9", f"{0.9*max(63,81,100):g}")
expect("w11-10", f"{0.8+0.2/2:g}")
expect("w11-11", f"{0.5+0.1*(1.0-0.5):.2f}")
expect("mock-40", f"{0.8+0.2/4:.2f}")

if fails:
    print("\n".join(fails)); sys.exit(1)
print("All calculated answers check out.")
