def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []

    if mode == "column":
        matrix = zip(*matrix)

    for row in matrix:
        means.append(sum(row)/len(row))
    return means