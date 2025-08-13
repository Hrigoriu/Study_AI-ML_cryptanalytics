import math

# Вектор і ціни
v = [2, 5, 10]
p = [100, 50, 10]
dot = sum([vi * pi for vi, pi in zip(v, p)])
print("Dot product (portfolio value):", dot)

# Норма
norm = math.sqrt(sum([vi ** 2 for vi in v]))
print("Norm of v:", norm)

# Матриці множення (ручний приклад)
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
C = [[0, 0], [0, 0]]
for i in range(2):
    for j in range(2):
        C[i][j] = A[i][0] * B[0][j] + A[i][1] * B[1][j]
print("A x B =", C)


# Чисельна похідна f(x)=x^2 в x=2
def f(x): return x * x


h = 0.1
approx_deriv = (f(2 + h) - f(2)) / h
print("Approx deriv at x=2 with h=0.1:", approx_deriv)
print("Analytic deriv f'(2) = 2*2 =", 4)
