'''
Problem 1: hash join
q(A, B, C) :- R1(A, B), R2(B, C)

R1 and R2 share the attribute B, so that is what we join on.
The idea is to hash R2 by B one time, then go through R1 and look up
each tuple's B in the hash map to find everything it joins with.
'''
from collections import defaultdict # a dictionary that starts every new key with an empty list
from common import load_dataset, timed # helpers for reading the files and timing


def hash_join(R1, R2): # joins R1(A,B) with R2(B,C) on B, returns a list of (a, b, c)
    # build step: h[b] holds every c that shows up next to that b in R2,
    # aka h[b] = { t in R2 | t.B = b } from the problem statement.
    # we only go over R2 once to make it.
    h = defaultdict(list)
    for b, c in R2:
        h[b].append(c)

    # probe step: for each tuple in R1 we look up its b in the hash map
    # and report (a, b, c) for every c in h[b].
    out = [] # will hold the final join result
    for t in R1: # t is (a, b). in problem 3 t can be longer, and b is still its last value
        b = t[-1]
        for c in h.get(b, ()): # if b is not in R2 we get nothing back
            out.append(t + (c,)) # (a, b) with c added at the end is (a, b, c)
    return out # total time is O(|R1| + |R2| + OUT)


def nested_loop_join(R1, R2): # the slow way, only used to check the answer
    # compares every tuple in R1 against every tuple in R2 and keeps
    # the ones where the two b values are equal. this is O(|R1| * |R2|).
    return [(a, b, c) for a, b in R1 for b2, c in R2 if b == b2]

# for print statements 
def main():
    R1, R2 = load_dataset("problem1_hash_join", ["R1", "R2"]) # R1.txt is R1(A,B) and R2.txt is R2(B,C)
    print(f"R1 has {len(R1)} tuples and R2 has {len(R2)} tuples")

    result, secs = timed(hash_join, R1, R2) # runs the hash join 5 times and keeps the fastest time
    print(f"the hash join found {len(result)} tuples in {secs * 1000:.3f} ms (fastest of 5 runs)")

    reference = nested_loop_join(R1, R2)
    same = sorted(result) == sorted(reference) # sorted first because the two come out in a different order
    print(f"same result as the nested loop join: {same} (it found {len(reference)} tuples)")

    # a set drops repeats, so the sizes are only equal if no tuple shows up twice
    print(f"no repeated tuples in the result: {len(set(result)) == len(result)}")

    print("first 10 tuples of the result as (A, B, C):")
    for t in sorted(result)[:10]: # only the first 10 so it doesn't fill the whole screen but you can edit it
        print("  ", t)


if __name__ == "__main__":
    main()
