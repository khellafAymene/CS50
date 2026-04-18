import csv
import sys


def main():
    if len(sys.argv) != 3:
        print("Erorr message")
        sys.exit(1)
    DataBase = sys.argv[1]
    DNA_sequnce = sys.argv[2]
    file_DB = open(DataBase, "r")
    data_DB = csv.DictReader(file_DB)
    file_DNA = open(DNA_sequnce, "r")
    data_DNA = file_DNA.read()
    small_DNA = ["AGATC", "AATG", "TATC"]
    large_DNA = ["AGATC", "TTTTTTCT", "AATG", "TCTAG", "GATA", "TATC", "GAAA", "TCTG"]
    DNA = []
    test_DNA = []
    if DataBase == "databases/large.csv":
        for i in large_DNA:
            x = str(longest_match(data_DNA, i))
            DNA += [x]
    else:
        for i in small_DNA:
            x = str(longest_match(data_DNA, i))
            DNA += [x]

    for row in data_DB:
        test_DNA = []
        if DataBase == "databases/large.csv":
            for i in large_DNA:
                x = row[i]
                test_DNA += [x]
        else:
            test_DNA = [row["AGATC"], row['AATG'], row['TATC']]
        if test_DNA == DNA:
            print(row['name'])
            file_DNA.close()
            sys.exit(0)
    file_DNA.close()
    file_DB.close()
    print("No match")


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in seqeuence, return longest run found
    return longest_run


main()
