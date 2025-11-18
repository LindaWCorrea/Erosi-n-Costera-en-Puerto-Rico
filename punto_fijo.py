import numpy as np

# Datos dados
VS = 5.0
RS = 100
RL = 3300
IS = 1e-12
n = 1.7
VT = 25.85e-3

# f(VD) corregida
def f(VD):
    return IS*(np.exp(VD/(n*VT)) - 1) - (VS - VD)/(RS + RL)

# g(VD) EXACTA según dada
def g(VD):
    return n * VT * np.log( ((VS - VD) / ((RS + RL) * IS) + 1))

# Criterios iniciales
x = 0.5          
tol = 1e-10
max_iter = 100

# Listas para tabla
iteraciones = []
p_values = []
diff_values = []

# Algoritmo de Punto Fijo
for n_iter in range(1, max_iter + 1):
  x_new = g(x)
  diff = abs(x_new - x)
  iteraciones.append(n_iter)
  p_values.append(x_new)
  diff_values.append(diff)
  if diff < tol:
    break
  x = x_new

# La solución es el último p_value
solucion = p_values[-1]

print("n".ljust(5), "p_n".ljust(22), "|p_n - p_{n-1}|")
for i in range(len(iteraciones)):
    print(str(iteraciones[i]).ljust(5),
          f"{p_values[i]:.16f}".ljust(22),
          f"{diff_values[i]:.3e}")

print(f"Solución aproximada: VD = {solucion:.10f}")