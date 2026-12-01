from sympy import Matrix


def format_matrix(target_matrix):
    """Return a clean row-by-row string representation of a Matrix."""
    formatted_rows = []
    for row_index in range(target_matrix.rows):
        row_elements = "  ".join(
            str(target_matrix[row_index, col_index])
            for col_index in range(target_matrix.cols)
        )
        formatted_rows.append(f"[ {row_elements} ]")
    return "\n".join(formatted_rows)


def check_system_consistency(coefficient_matrix, constant_matrix):
    """Check if a system of linear equations is consistent using matrix rank."""
    augmented_matrix = coefficient_matrix.row_join(constant_matrix)

    rank_coefficient = coefficient_matrix.rank()
    rank_augmented = augmented_matrix.rank()

    print("\n" + "-" * 36)
    print("Matrix A (3x3):")
    print(format_matrix(coefficient_matrix))

    print("-" * 36)
    print("Matrix B (3x1):")
    print(format_matrix(constant_matrix))

    print("-" * 36)
    print("Rank of A    :", rank_coefficient)
    print("Rank of [A|B]:", rank_augmented)

    print("-" * 36)
    if rank_coefficient == rank_augmented:
        print("System is CONSISTENT.")
        if rank_coefficient == coefficient_matrix.cols:
            print("Rank of Matrix A=Rank of Argumented Matrix= Number of Variables")
            print("It has a UNIQUE solution.")
        else:
            print("Number of Variables>Rank of Argumented Matrix=Rank of Matrix A")
            print("It has INFINITELY MANY solutions.")
            
    else:
        print("")
        print("System is INCONSISTENT (no solution).")
        print("Rank of Matrix A is not equal to Rank of Augumented Matrix")
    print("-" * 36)


def main():
    """Set up matrices and run the check."""
    A_matrix = Matrix([
        [1, 2, 3],
        [2, 4, 6],
        [1, 1, 1]
    ])

    B_matrix = Matrix([
        [6],
        [12],
        [3]
    ])

    try:
        if (
            A_matrix.rows != 3
            or A_matrix.cols != 3
            or B_matrix.rows != 3
            or B_matrix.cols != 1
        ):
            raise ValueError("A_matrix must be 3x3 and B_matrix must be 3x1.")

        check_system_consistency(A_matrix, B_matrix)

    except Exception as runtime_error:
        print("-" * 36)
        print("Error:", runtime_error)
        print("-" * 36)


if __name__ == "__main__":
    main()
