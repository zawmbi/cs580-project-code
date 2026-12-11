'''
Problem 6: 4-line join on MySQL
q(A1, A2, A3, A4, A5) :- R1(A1, A2), R2(A2, A3), R3(A3, A4), R4(A4, A5)

Loads the problem 5 dataset into MySQL, runs the 4 line join there, and
compares the result with problem 2.

Needs a running MySQL server and: pip install mysql-connector-python
'''
import getpass
import mysql.connector
from common import load_dataset, timed
from problem2 import line_join

HOST = "localhost"
PORT = 3306
USER = "root"
DATABASE = "cs580_project"

QUERY = """
    SELECT R1.A1, R1.A2, R2.A3, R3.A4, R4.A5
    FROM R1
    JOIN R2 ON R1.A2 = R2.A2
    JOIN R3 ON R2.A3 = R3.A3
    JOIN R4 ON R3.A4 = R4.A4
"""


def run_query(cursor): # runs the join on MySQL and returns every row
    cursor.execute(QUERY)
    return cursor.fetchall()


def main():
    password = getpass.getpass(f"MySQL password for {USER}: ") # typed in, so it is not saved in the code
    connection = mysql.connector.connect(host=HOST, port=PORT, user=USER, password=password)
    cursor = connection.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")
    cursor.execute(f"USE {DATABASE}")

    # makes the tables R1 to R4 and fills them with the problem 5 dataset
    relations = load_dataset("problem5_selective_4line", ["R1", "R2", "R3", "R4"])
    for i in range(1, 5):
        cursor.execute(f"DROP TABLE IF EXISTS R{i}")
        cursor.execute(f"CREATE TABLE R{i} (A{i} INT, A{i + 1} INT)") # Ri has the columns (Ai, Ai+1)
        cursor.executemany(f"INSERT INTO R{i} VALUES (%s, %s)", relations[i - 1])
    connection.commit()

    result, secs = timed(run_query, cursor) # runs it 5 times and keeps the fastest time
    print(f"MySQL found {len(result)} tuples in {secs * 1000:.3f} ms (fastest of 5 runs)")

    same = sorted(result) == sorted(line_join(relations)) # sorted first because the two can come out in a different order
    print(f"same result as problem 2: {same}")

    connection.close()


if __name__ == "__main__":
    main()
