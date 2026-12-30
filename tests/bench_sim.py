"""Mesure, sans interface, le temps de calcul des chemins dans le scénario de l'application
(portes colorées, 20 % d'obstacles, grands obstacles, changements dynamiques)."""
import os, sys, statistics as st
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from simulation import Simulation

def run(n, level, diag, seed, budget=50.0, max_steps=800, door_rate=0.03):
    s = Simulation(n, n, seed=seed)
    s.level, s.diagonals, s.budget_ms, s.door_rate = level, diag, budget, door_rate
    s.enable_doors(True)
    s.random_obstacles(0.20)
    s.set_start_color(seed % 5)
    rec = []
    orig = s.plan
    def plan(count=True):
        r = orig(count)
        rec.append((r.time_ms, r.explored, r.found, r.timed_out, r.nodes, r.pushes, count))
        return r
    s.plan = plan
    s.start_run()
    k = 0
    while s.status == "running" and k < max_steps:
        s.step(); k += 1
    return s.status, k, rec

if __name__ == "__main__":
    SEEDS = range(1, 6)
    print(f"{'N':>4} {'niv':>3} {'dir':>3} | {'calculs':>7} {'moy ms':>7} {'max ms':>7} {'cases moy':>9} {'repli %':>7} {'arrivés':>7}")
    for n in (60, 80, 100):
        for level in (1, 2, 3):
            for diag in (False, True):
                allr, arr = [], 0
                for sd in SEEDS:
                    status, k, rec = run(n, level, diag, sd)
                    allr += rec; arr += status == "arrived"
                ts = [r[0] for r in allr]
                print(f"{n:>4} {level:>3} {'8' if diag else '4':>3} | {len(allr):>7} {st.mean(ts):7.2f} {max(ts):7.1f} "
                      f"{st.mean(r[1] for r in allr):9.0f} {100*sum(r[3] for r in allr)/len(allr):7.1f} {arr:>4}/{len(list(SEEDS))}")
