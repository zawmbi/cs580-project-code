'''
Shared helpers for the problems that load a dataset and time a run.
'''
import os
import time

# the data folder sits next to this file, so this works no matter where we run it from
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def load_relation(path): # reads one relation file into a list of (int, int) tuples
    # each line of the file is one tuple, aka two integers with a space between them.
    # schema.json says the data uses set semantics, so a tuple that
    # shows up twice in the file only gets kept once.
    seen = set() # every tuple we have read so far, so checking for a repeat is fast
    rel = [] # will hold the tuples in the same order as the file
    with open(path) as f:
        for line in f:
            parts = line.split() # splits on the space, so "3 7" becomes ["3", "7"]
            if not parts: # skips blank lines
                continue
            t = (int(parts[0]), int(parts[1]))
            if t not in seen:
                seen.add(t)
                rel.append(t)
    return rel


def load_dataset(folder, names): # loads several relations from data/<folder>/
    # names is a list like ["R1", "R2"], and each one is read from
    # data/<folder>/<name>.txt. they come back in the same order as names.
    return [load_relation(os.path.join(DATA_DIR, folder, n + ".txt")) for n in names]


def timed(fn, *args, repeats=5): # runs fn(*args) a few times, returns (result, fastest time in seconds)
    # we keep the fastest run and not the average, because the slower runs
    # are mostly other things on the computer getting in the way.
    best = float("inf") # starts at infinity so the first run always beats it
    result = None
    for _ in range(repeats):
        t0 = time.perf_counter()
        result = fn(*args)
        best = min(best, time.perf_counter() - t0) # how long it took, kept only if it is the fastest so far
    return result, best
