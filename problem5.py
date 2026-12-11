'''
Problem 5: 4-line join on the selective dataset
q(A1, A2, A3, A4, A5) :- R1(A1, A2), R2(A2, A3), R3(A3, A4), R4(A4, A5)

Same query and same comparison as problem 4, on a dataset where
most tuples do not make it into the final result.
'''
from common import load_dataset
from problem1 import hash_join
from problem4 import run_4line


def main():
    run_4line("problem5_selective_4line") # same run as problem 4, only the dataset changes

    # the size of the result after each join in problem 3
    R1, R2, R3, R4 = load_dataset("problem5_selective_4line", ["R1", "R2", "R3", "R4"])
    out = R1
    for name, R in [("R2", R2), ("R3", R3), ("R4", R4)]:
        out = hash_join(out, R)
        print(f"problem 3 has {len(out)} tuples after joining with {name}")


if __name__ == "__main__":
    main()
