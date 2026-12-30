"""A* exact avec budget B ; si le budget est dépassé, A* pondéré (poids w) avec budget B/2."""
import os, sys, random, statistics as st
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from algorithms import random_grid, maze_grid, shortest_path

bad = 0; ratios = {w: [] for w in (1.5, 2.0, 3.0)}; expl = {1.0: [], 1.5: [], 2.0: [], 3.0: []}
for n in (60, 100):
    for diag in (False, True):
        for i in range(20):
            g, s, t = random_grid(n, n, 0.25, random.Random(500 + i))
            opt = shortest_path(g, s, t, diag)
            if not opt.found: continue
            expl[1.0].append(opt.explored)
            for w in (1.5, 2.0, 3.0):
                r = shortest_path(g, s, t, diag, weight=w)
                ratios[w].append(r.cost / opt.cost); expl[w].append(r.explored)
                if r.cost > w * opt.cost + 1e-9: bad += 1
print("violations de la borne cout <= w x optimal :", bad, flush=True)
for w in ratios:
    print(f"w={w}: cout moy/opt = {st.mean(ratios[w]):.3f}  max = {max(ratios[w]):.3f}  cases moy = {st.mean(expl[w]):.0f} (w=1 : {st.mean(expl[1.0]):.0f})", flush=True)

def trial(g, s, t, B, w):
    a = shortest_path(g, s, t, False, budget_ms=B)
    if a.found: return "exact", a.cost, a.time_ms
    if w is None: return "repli", None, a.time_ms
    b = shortest_path(g, s, t, False, budget_ms=B / 2, weight=w)
    if b.found: return "pondere", b.cost, a.time_ms + b.time_ms
    return "repli", None, a.time_ms + b.time_ms

makers = (("aleatoire 25 %", lambda i: random_grid(100, 100, 0.25, random.Random(900 + i))),
          ("labyrinthe", lambda i: maze_grid(100, 100, random.Random(900 + i))))
for nom, make in makers:
    insts = [make(i) for i in range(20)]
    opts = [shortest_path(g, s, t, False) for g, s, t in insts]
    print(f"\n100x100 {nom}, 4 directions (A* exact sans budget : {st.mean(o.time_ms for o in opts):.1f} ms en moyenne)", flush=True)
    for B in (1.0, 3.0, 10.0):
        print(f" budget {B} ms", flush=True)
        for w in (None, 2.0, 3.0):
            res = [(trial(g, s, t, B, w), o.cost) for (g, s, t), o in zip(insts, opts) if o.found]
            n = len(res); ex = sum(r[0][0] == "exact" for r in res); pw = sum(r[0][0] == "pondere" for r in res)
            rat = [r[0][1] / r[1] for r in res if r[0][0] == "pondere"]
            print(f"   w={w}: chemin complet {ex + pw}/{n} (exact {ex}, pondere {pw}), cout moy/opt des ponderes = "
                  f"{(st.mean(rat) if rat else float('nan')):.3f}, temps moyen {st.mean(r[0][2] for r in res):.2f} ms", flush=True)
