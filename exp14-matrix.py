print("ADDITION OF TWO MATRICES")


def add_matrix(A, B):
    result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(len(A)):
        for j in range(len(B)):
            result[i][j] = A[i][j] + B[i][j]
    for k in result:
        print(k)


A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
B = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]

add_matrix(A, B)

print("TRANSPOSE OF MATRIX")


def transpose_matrix(X):
    result = [[0, 0, 0], [0, 0, 0]]
    for i in range(len(A)):
        for j in range(len(X[0])):
            result[j][i] = X[i][j]
    for r in result:
        print(r)


X = [[1, 2], [3, 4], [5, 6]]
transpose_matrix(X)
