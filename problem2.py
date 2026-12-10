'''
Problem 2: line join in O(N + OUT) time

Simplified version of the Yannakakis algorithm.
First the tuples that are not part of any result are removed with two
passes of semijoins, then the relations are joined from left to right.
'''
from collections import defaultdict


def line_join(relations): # relations is the list [R1, ..., Rk], returns a list of (a1, ..., ak+1)
    k = len(relations)
    rels = [list(R) for R in relations] # copies, so the relations passed in are not changed

    # pass 1, right to left: each relation only keeps the tuples whose second
    # value shows up as a first value in the relation to its right.
    for i in range(k - 2, -1, -1):
        firsts = {x for x, y in rels[i + 1]}
        rels[i] = [(x, y) for x, y in rels[i] if y in firsts]

    # pass 2, left to right: each relation only keeps the tuples whose first
    # value shows up as a second value in the relation to its left.
    for i in range(1, k):
        seconds = {y for x, y in rels[i - 1]}
        rels[i] = [(x, y) for x, y in rels[i] if x in seconds]

    # join step: every tuple that is left is part of at least one result.
    # out starts as R1 and each round joins it with the next relation,
    # the same way as the hash join in problem 1.
    out = rels[0]
    for i in range(1, k):
        h = defaultdict(list) # h[x] holds every y that shows up next to that x
        for x, y in rels[i]:
            h[x].append(y)
        out = [t + (y,) for t in out for y in h[t[-1]]] # t[-1] is the last value of the partial result
    return out # total time is O(N + OUT) for a fixed k
