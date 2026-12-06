import os

def read_network(filename):

    if not os.path.exists(filename):
        raise FileNotFoundError("The file does not exist.")

    with open(filename, "r") as file:
        lines = file.readlines()

    if not lines:
        raise ValueError("The file is empty.")

    first_line = lines[0].split()

    if len(first_line) != 2:
        raise ValueError("Invalid first line.")

    n = int(first_line[0])
    m = int(first_line[1])

    if n <= 0 or m < 0:
        raise ValueError("Invalid number of nodes or edges.")

    if len(lines) != m + 1:
        raise ValueError("Incorrect number of edges.")

    edges = []

    for line in lines[1:]:
        values = line.split()

        if len(values) != 2:
            raise ValueError("Invalid edge format.")

        u = int(values[0])
        v = int(values[1])

        if u < 1 or u > n or v < 1 or v > n:
            raise ValueError("Node number out of range.")

        if u == v:
            raise ValueError("Self-loops are not allowed.")

        if (u, v) in edges or (v, u) in edges:
            raise ValueError("Duplicate edges are not allowed.")

        edges.append((u, v))

    return n, m, edges

def build_adjacency_matrix(n, edges):

    matrix = []

    for i in range(n):
        row = [0] * n
        matrix.append(row)

    for u, v in edges:
        matrix[u - 1][v - 1] = 1
        matrix[v - 1][u - 1] = 1

    return matrix

def display_matrix(matrix):

    print("Adjacency matrix:")

    for row in matrix:
        print(*row)

def calculate_degrees(matrix):

    degrees = []

    for row in matrix:
        degree = sum(row)
        degrees.append(degree)

    return degrees

def display_node_information(matrix, degrees):

    for i in range(len(matrix)):

        neighbors = []

        for j in range(len(matrix[i])):

            if matrix[i][j] == 1:
                neighbors.append(j + 1)

        print(f"Node {i + 1}:")
        print(f"  Degree: {degrees[i]}")
        print(f"  Neighbors: {neighbors}")

def analyze_network(degrees):

    max_degree = max(degrees)

    highest_degree_nodes = []

    isolated_nodes = []

    for i in range(len(degrees)):

        if degrees[i] == max_degree:
            highest_degree_nodes.append(i + 1)

        if degrees[i] == 0:
            isolated_nodes.append(i + 1)

    print("\nMaximum degree:", max_degree)
    print("Node(s) with maximum degree:", highest_degree_nodes)

    print("Isolated nodes:", isolated_nodes)

def main():

    try:
        n, m, edges = read_network("retea.txt")

        print("Number of nodes:", n)
        print("Number of edges:", m)

        matrix = build_adjacency_matrix(n, edges)

        display_matrix(matrix)

        degrees = calculate_degrees(matrix)

        display_node_information(matrix, degrees)

        analyze_network(degrees)

    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()