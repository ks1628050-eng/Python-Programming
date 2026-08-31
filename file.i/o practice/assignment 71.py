import numpy as np

# Create two 3x3 random matrices
matrix1 = np.random.randint(1, 10, (3, 3))
matrix2 = np.random.randint(1, 10, (3, 3))

# Matrix operations
add_matrix = matrix1 + matrix2
sub_matrix = matrix1 - matrix2
mul_matrix = matrix1 @ matrix2  # Matrix multiplication

def display_matrix_info(name, matrix):
	print(f"\n{name}:")
	print(matrix)
	print(f"Shape: {matrix.shape}")
	print(f"Dimensions (ndim): {matrix.ndim}")
	print(f"Dtype: {matrix.dtype}")
	print(f"Rank: {np.linalg.matrix_rank(matrix)}")
	print(f"Flatten: {matrix.flatten()}")

print("Matrix 1:")
print(matrix1)
print("Matrix 2:")
print(matrix2)

display_matrix_info("Addition", add_matrix)
display_matrix_info("Subtraction", sub_matrix)
display_matrix_info("Multiplication", mul_matrix)
