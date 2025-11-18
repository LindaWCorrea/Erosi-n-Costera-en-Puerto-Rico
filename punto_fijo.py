# ---------------------------------------------------------
# Problema 1(b): Método de Punto Fijo
# ---------------------------------------------------------

import numpy as np

# Datos dados
VS = 5.0
RS = 100
RL = 3300
IS = 1e-12
n_diode = 1.7  # Renombrado para evitar conflicto con contador de iteraciones
VT = 25.85e-3

# f(VD) original - CORREGIDA: debe ser (RS + RL) en el denominador
def f(VD):
    return IS*(np.exp(VD/(n_diode*VT)) - 1) - (VS - VD)/(RS + RL)

# g(VD) EXACTA según dada
def g(VD):
    return n_diode * VT * np.log(((VS - VD) / ((RS + RL) * IS)) + 1)

# Criterios iniciales
x = 0.5          
tol = 1e-10
max_iter = 100

# Listas para tabla
iteraciones = []
p_values = []
f_values = []

# Algoritmo de Punto Fijo
for n_iter in range(1, max_iter + 1):
    x_new = g(x)
    fp = abs(f(x_new))

    iteraciones.append(n_iter)
    p_values.append(x_new)
    f_values.append(fp)

    # Verificar convergencia
    if fp < tol:
        break
    
    # Actualizar x para la siguiente iteración
    x = x_new

# Resultados
print("=" * 60)
print("MÉTODO DE PUNTO FIJO - SOLUCIÓN DE CIRCUITO CON DIODO")
print("=" * 60)
print(f"\nParámetros:")
print(f"  VS = {VS} V")
print(f"  RS = {RS} Ω")
print(f"  RL = {RL} Ω")
print(f"  IS = {IS} A")
print(f"  n = {n_diode}")
print(f"  VT = {VT*1000} mV")
print(f"\nValor inicial: x₀ = {0.5}")
print(f"Tolerancia: {tol}")
print(f"\nIteraciones realizadas: {len(iteraciones)}")
print("=" * 60)
print()

# Tabla de resultados
print("n".ljust(5), "p_n".ljust(22), "|f(p_n)|")
print("-" * 60)
for i in range(len(iteraciones)):
    print(str(iteraciones[i]).ljust(5),
          f"{p_values[i]:.16f}".ljust(22),
          f"{f_values[i]:.3e}")

print("=" * 60)
print(f"\nSolución encontrada: VD ≈ {p_values[-1]:.16f} V")
print(f"Error final: |f(VD)| = {f_values[-1]:.3e}")
print("=" * 60)
