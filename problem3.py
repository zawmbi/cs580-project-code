'''
Problem 3: simple line join

Joins the relations one at a time from left to right with the hash join
from problem 1: first R1 with R2, then that result with R3, and so on until Rk.
'''
from problem1 import hash_join


def simple_line_join(relations): # relations is the list [R1, ..., Rk], returns a list of (a1, ..., ak+1)
    out = list(relations[0]) # starts as R1
    for R in relations[1:]:
        out = hash_join(out, R) # joins the result so far with the next relation
    return out # nothing is removed first, so a result in the middle can be much bigger than OUT
