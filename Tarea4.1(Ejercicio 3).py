import numpy as np
import matplotlib.pyplot as plt

# Función a derivar
def f(x):
    return x**3 - 2*x**2 + x

# Derivada analítica
def df_analytical(x):
    return 3*x**2 - 4*x + 1

# Métodos de diferencias finitas
def forward_diff(f, x, h=0.2):
    return (f(x + h) - f(x)) / h

def backward_diff(f, x, h=0.2):
    return (f(x) - f(x - h)) / h

def central_diff(f, x, h=0.2):
    return (f(x + h) - f(x - h)) / (2*h)

# Intervalo de evaluación
a = -1.0
b = 2.0
x_vals = np.linspace(a, b, 100)
df_exact = df_analytical(x_vals)

# Aproximaciones numéricas
df_forward = forward_diff(f, x_vals)
df_backward = backward_diff(f, x_vals)
df_central = central_diff(f, x_vals)

# Errores absolutos
error_forward = np.abs(df_forward - df_exact)
error_backward = np.abs(df_backward - df_exact)
error_central = np.abs(df_central - df_exact)

# Gráfica de la función y derivadas
plt.figure(figsize=(10, 6))
plt.plot(x_vals, f(x_vals), '-', label='Función f(x)=x^3 - 2x^2 + x')
plt.plot(x_vals, df_exact, 'k-', label='Derivada Analítica f\'(x)=3x^2 - 4x + 1')
plt.plot(x_vals, df_forward, 'r--', label='Diferencias hacia adelante')
plt.plot(x_vals, df_backward, 'g-.', label='Diferencias hacia atrás')
plt.plot(x_vals, df_central, 'b:', label='Diferencias centradas')
plt.xlabel('x')
plt.ylabel("Derivada")
plt.legend()
plt.title("Comparación de Métodos de Diferenciación Numérica")
plt.grid()
plt.savefig("diferenciacion_aproximaciones_pol.png")
plt.show()

# Gráfica de errores
plt.figure(figsize=(10, 6))
plt.plot(x_vals, error_forward, 'r--', label='Error hacia adelante')
plt.plot(x_vals, error_backward, 'g-.', label='Error hacia atrás')
plt.plot(x_vals, error_central, 'b:', label='Error centrada')
plt.xlabel('x')
plt.ylabel("Error absoluto")
plt.legend()
plt.title("Errores en Diferenciación Numérica")
plt.grid()
plt.savefig("diferenciacion_errores_pol.png")
plt.show()
