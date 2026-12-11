'''
Problem 4: 4-line join on the random dataset
q(A1, A2, A3, A4, A5) :- R1(A1, A2), R2(A2, A3), R3(A3, A4), R4(A4, A5)

Runs the line join from problem 2 and the simple line join from problem 3
on the same dataset, then compares the results and the running times.
'''
from common import load_dataset, timed
from problem2 import line_join
from problem3 import simple_line_join


def run_4line(folder): # runs problem 2 and problem 3 on the dataset in data/<folder>/
    R1, R2, R3, R4 = load_dataset(folder, ["R1", "R2", "R3", "R4"])
    relations = [R1, R2, R3, R4]
    print(f"R1, R2, R3 and R4 have {len(R1)}, {len(R2)}, {len(R3)} and {len(R4)} tuples")

    result2, secs2 = timed(line_join, relations) # runs it 5 times and keeps the fastest time
    print(f"the line join from problem 2 found {len(result2)} tuples in {secs2 * 1000:.3f} ms (fastest of 5 runs)")

    result3, secs3 = timed(simple_line_join, relations)
    print(f"the simple line join from problem 3 found {len(result3)} tuples in {secs3 * 1000:.3f} ms (fastest of 5 runs)")

    same = sorted(result2) == sorted(result3) # sorted first because the two can come out in a different order
    print(f"both return the same result: {same}")

    print("first 10 tuples of the result as (A1, A2, A3, A4, A5):")
    for t in sorted(result2)[:10]: # only the first 10 so it doesn't fill the whole screen
        print("  ", t)


if __name__ == "__main__":
    run_4line("problem4_random_4line")
