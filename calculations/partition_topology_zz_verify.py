"""Prueft, dass der zz-Patch das Ergebnis nicht aendert, und misst den Gewinn.

Aufruf:  python3 -I partition_topology_zz_verify.py <pfad-zu-alter-datei> <pfad-zu-neuer-datei>

Berichtet zweierlei und behauptet nichts darueber hinaus:
  1. die groesste Abweichung zwischen beiden Fassungen ueber mehrere
     Registergroessen - erwartet wird exakt null;
  2. die Laufzeit beider Fassungen fuer denselben Graphen.
"""
import sys, time, importlib.util, numpy as np

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

alt = load("alt", sys.argv[1])
neu = load("neu", sys.argv[2])

print("Teil 1 - zz einzeln, zufaellige Zustaende")
rng = np.random.default_rng(0)
worst = 0.0
for n in (6, 9, 12, 14):
    psi = rng.normal(size=2**n) + 1j*rng.normal(size=2**n)
    for a, b in ((0, 1), (2, 5), (0, n-1), (n-2, n-1)):
        for g in (0.0, 0.37, 0.5, -1.2):
            d = float(np.abs(alt.zz(psi, a, b, g, n) - neu.zz(psi, a, b, g, n)).max())
            worst = max(worst, d)
print(f"  groesste Abweichung ueber alle Faelle: {worst:.3e}\n")

print("Teil 2 - vollstaendiger QAOA-Lauf, 48 Schichten, ein Graph je Groesse")
print(f"  {'n':>3} {'Kanten':>7} {'alt [s]':>9} {'neu [s]':>9} {'Faktor':>7} {'Abweichung':>12}")
for n in (12, 14, 16, 18):
    m = int(1.5 * n)
    edges = alt.make_graph("random", n, m, seed=1)
    t = time.time(); A = np.array(alt.qaoa(n, edges, 48)); ta = time.time() - t
    t = time.time(); B = np.array(neu.qaoa(n, edges, 48)); tb = time.time() - t
    d = float(np.abs(A - B).max())
    print(f"  {n:>3} {m:>7} {ta:9.2f} {tb:9.2f} {ta/tb:7.2f} {d:12.1e}")

print("\nEine Abweichung von null heisst: identisches Ergebnis, nur schneller.")
print("Sie heisst nicht, dass das Ergebnis richtig ist - das sagt diese Pruefung nicht.")
