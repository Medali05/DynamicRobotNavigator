import os, sys, statistics as st
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from simulation import Simulation
def run(n, seed, budget, adaptive, max_steps=500):
    s = Simulation(n, n, seed=seed); s.level = 3; s.budget_ms = budget; s.adaptive = adaptive
    s.enable_doors(True); s.random_obstacles(0.20); s.set_start_color(seed % 5)
    rec = []; orig = s.plan
    def plan(count=True):
        r = orig(count); rec.append((r.time_ms, r.found, r.timed_out, s.approx)); return r
    s.plan = plan; s.start_run(); k = 0
    while s.status == "running" and k < max_steps: s.step(); k += 1
    return s.status, k, s.travelled, rec
for n in (60, 80):
    for B in (0.5, 2.0, 50.0):
        for ad in (False, True):
            tot = []; arr = 0; steps = []; plans = 0; fb = 0; ap = 0
            for sd in range(1, 7):
                stt, k, tr, rec = run(n, sd, B, ad)
                arr += stt == "arrived"; steps.append(k); plans += len(rec)
                fb += sum(r[2] and not r[3] for r in rec); ap += sum(r[3] for r in rec); tot += [r[0] for r in rec]
            print(f"{n}x{n} budget {B:>4} ms adaptatif={ad!s:5}: arrivés {arr}/6, pas moy {st.mean(steps):6.1f}, calculs {plans:4d}, "
                  f"repli {100*fb/plans:5.1f} %, A* pondéré {100*ap/plans:5.1f} %, temps moy/calcul {st.mean(tot):.2f} ms", flush=True)
