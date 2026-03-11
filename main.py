import numpy as np
import matplotlib.pyplot as plt
def f(x):
    x = np.asarray(x, dtype=float)
    return np.sin(x/3+np.exp(np.sin(x/3)**2))

#узлы интерполяции -- равномерные и чебышева
def uniform_nodes(a, b, n):
    return np.linspace(a, b, n)

def chebyshev_nodes(a,b,n):
    i = np.arange(n)
    xi = ((a+b)/2)+((b-a)/2)*np.cos(((2*i+1)/(2*n))*np.pi)
    return xi

def lagrange_eval(x, y, t):
    p = np.zeros_like(t, dtype=float)
    n = len(x)
    for i in range(n):
        Li = np.ones_like(t, dtype=float)
        for j in range(n):
            if j == i:
                continue
            Li *= (t - x[j]) / (x[i] - x[j])
        p += y[i] * Li
    return p
#функция построения графиков для разнхы случаев
def run_case(a, b, x_nodes, n):
    y_nodes = f(x_nodes)

    idx = np.argsort(x_nodes)
    x_nodes = x_nodes[idx]
    y_nodes = y_nodes[idx]

    x_interp = 0.5 * (x_nodes[:-1] + x_nodes[1:])
    y_true = f(x_interp)
    p_interp = lagrange_eval(x_nodes, y_nodes, x_interp)

    max_err = float(np.max(np.abs(p_interp - y_true)))

    x_fun = np.linspace(a, b, 1000)
    y_fun = f(x_fun)

    plt.figure(figsize=(7,4))
    plt.plot(x_fun, y_fun, color='indigo', linewidth=2, label=f'функция')
    plt.plot(x_interp, p_interp, color='darkcyan', linewidth=2, linestyle='--', label=f'результат интерполяции, n={n}')
    plt.plot([a, x_interp[0]],     [f(a),      p_interp[0]],  color='darkcyan', linestyle='--') ## эти две строчки для того, чтобы по бокам не было пусто
    plt.plot([x_interp[-1], b],    [p_interp[-1], f(b)],      color='darkcyan', linestyle='--')
    plt.scatter(x_interp, p_interp, color='darkcyan', s=22, zorder=1)

    plt.xlabel('x'); plt.ylabel('f(x)')
    plt.xlim(a, b); plt.legend(); plt.grid(True, alpha=0.3); plt.tight_layout(); plt.show()

    print(f"Максимальная ошибка интерполяции при n={n} равна {max_err:.6e}")
    #return max_err
a = 0; b = 10;
for n in (5, 15, 50, 100):
    run_case(a, b, chebyshev_nodes(a, b, n), n)