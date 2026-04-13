def generate(numRows):
    triangle = []

    for i in range(numRows):
        # Start each row with 1s
        row = [1] * (i + 1)

        # Fill the inner values
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]

        triangle.append(row)

    return triangle


# Example 1
numRows = 5
print("Input:", numRows)
print("Output:", generate(numRows))

# Example 2
numRows = 1
print("\nInput:", numRows)
print("Output:", generate(numRows))