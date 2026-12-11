'''
Problem 7: triangle with a tail
q(A1, ..., A10) :- R1(A1, A2), R2(A2, A3), R3(A1, A3),
                   R4(A3, A4), R5(A4, A5), R6(A5, A6),
                   R7(A6, A7), R8(A7, A8), R9(A8, A9), R10(A9, A10)

R1, R2 and R3 make a triangle on A1, A2, A3, and R4 to R10 make a line that
starts at A3. Three algorithms are run on it: GenericJoin, the generalized
hypertree width algorithm and the fractional hypertree width algorithm.
'''
from collections import defaultdict
from common import load_dataset, timed
from problem1 import hash_join
from problem2 import line_join


def index(R): # h[x] is the set of every y that shows up next to x in R
    h = defaultdict(set)
    for x, y in R:
        h[x].add(y)
    return h


def generic_join(relations): # relations is the list [R1, ..., R10], returns a list of (a1, ..., a10)
    h = {} # h[i] is the index of Ri
    firsts = {} # firsts[i] is every first value in Ri
    for i in range(1, 11):
        h[i] = index(relations[i - 1])
        firsts[i] = set(h[i])

    # the variables are picked in the order A1, A2, ..., A10. each one can only
    # be a value that is in every relation with that variable.
    # A1, A2 and A3 are the triangle.
    out = []
    for a1 in firsts[1] & firsts[3]: # A1 is in R1 and R3
        for a2 in h[1][a1] & firsts[2]: # A2 is in R1 and R2
            for a3 in h[2][a2] & h[3][a1] & firsts[4]: # A3 is in R2, R3 and R4
                out.append((a1, a2, a3))

    # A4 to A10 are the tail. each round adds the next variable Ai to every tuple so far.
    for i in range(4, 11):
        longer = []
        for t in out:
            values = h[i][t[-1]] # Ai is in Ri, next to the last value of t
            if i < 10:
                values = values & firsts[i + 1] # Ai is also the first variable of R(i+1)
            for v in values:
                longer.append(t + (v,))
        out = longer
    return out # worst case time is O(N^5), the AGM bound of q


# the two hypertree width algorithms use the same tree: one bag for the triangle
# {A1, A2, A3}, then one bag for each relation in the tail.
# the only difference is how the triangle bag is computed.

def triangles_pairwise(R1, R2, R3): # joins R1 with R2, then keeps the tuples where (a1, a3) is in R3
    in_R3 = set(R3)
    return [(a1, a2, a3) for a1, a2, a3 in hash_join(R1, R2) if (a1, a3) in in_R3] # O(N^2)


def triangles_generic(R1, R2, R3): # GenericJoin on the triangle only
    h1, h2, h3 = index(R1), index(R2), index(R3)
    firsts2 = set(h2)
    out = []
    for a1 in set(h1) & set(h3): # A1 is in R1 and R3
        for a2 in h1[a1] & firsts2: # A2 is in R1 and R2
            for a3 in h2[a2] & h3[a1]: # A3 is in R2 and R3
                out.append((a1, a2, a3))
    return out # O(N^1.5)


def join_tail(triangles, tail): # triangles is a list of (a1, a2, a3), tail is the list [R4, ..., R10]
    # with the triangle as one relation, what is left is a line join, so problem 2 can do it.
    # problem 2 takes pairs, so each triangle is written as ((a1, a2), a3).
    T = [((a1, a2), a3) for a1, a2, a3 in triangles]
    out = line_join([T] + tail)
    return [t[0] + t[1:] for t in out] # ((a1, a2), a3, ..., a10) back to (a1, a2, a3, ..., a10)


def ghw_join(relations): # generalized hypertree width algorithm, O(N^2 + OUT)
    triangles = triangles_pairwise(relations[0], relations[1], relations[2]) # the bag needs 2 relations, so the width is 2
    return join_tail(triangles, relations[3:])


def fhw_join(relations): # fractional hypertree width algorithm, O(N^1.5 + OUT)
    triangles = triangles_generic(relations[0], relations[1], relations[2]) # the bag has fractional edge cover 1.5, so the width is 1.5
    return join_tail(triangles, relations[3:])


def main():
    names = ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9", "R10"]
    relations = load_dataset("problem7_triangle_tail", names)
    print(f"there are {len(relations)} relations and each one has {len(relations[0])} tuples")

    result_gj, secs_gj = timed(generic_join, relations) # each one runs 5 times and keeps the fastest time
    print(f"GenericJoin found {len(result_gj)} tuples in {secs_gj * 1000:.3f} ms (fastest of 5 runs)")

    result_ghw, secs_ghw = timed(ghw_join, relations)
    print(f"the generalized hypertree width algorithm found {len(result_ghw)} tuples in {secs_ghw * 1000:.3f} ms (fastest of 5 runs)")

    result_fhw, secs_fhw = timed(fhw_join, relations)
    print(f"the fractional hypertree width algorithm found {len(result_fhw)} tuples in {secs_fhw * 1000:.3f} ms (fastest of 5 runs)")

    same = sorted(result_gj) == sorted(result_ghw) == sorted(result_fhw) # sorted first because they can come out in a different order
    print(f"all three return the same result: {same}")

    print("first 10 tuples of the result as (A1, ..., A10):")
    for t in sorted(result_gj)[:10]: # only the first 10 so it doesn't fill the whole screen
        print("  ", t)


if __name__ == "__main__":
    main()
