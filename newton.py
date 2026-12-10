import math
import matplotlib.pyplot as plt
import numpy as np

def f(x: float) -> float:
    return x**2 - 5

def df(x: float) -> float:
    return 2 * x

def plotar_grafico(x0: float, estimativas: list[float], raiz_aprox: float) -> None:
    margem = max(1.5, abs(x0 - raiz_aprox) + 1.0)
    x_min = min(x0, raiz_aprox) - margem
    x_max = max(x0, raiz_aprox) + margem

    xs = np.linspace(x_min, x_max, 400)
    ys = [f(val) for val in xs]

    plt.figure(figsize=(9, 5))
    plt.axhline(0, color="black", linewidth=1)
    plt.plot(xs, ys, label="f(x) = x² - 5", linewidth=2)

    # Desenha as retas tangentes e o caminho das estimativas x0 -> x1 -> x2...
    pontos_x = [x0] + estimativas
    for i in range(len(estimativas)):
        xi = pontos_x[i]
        yi = f(xi)
        inclinacao = df(xi)
        x_prox = estimativas[i]

        # Reta tangente entre xi e x_prox (onde corta o eixo x)
        plt.plot([xi, x_prox], [yi, 0], linestyle="--", color="gray", alpha=0.8)
        plt.scatter([xi], [yi], color="orange", zorder=4)
        plt.annotate(
            f"x{i}",
            (xi, 0),
            textcoords="offset points",
            xytext=(0, -14),
            ha="center",
            fontsize=9,
        )

    plt.scatter(estimativas, [0] * len(estimativas), color="red", zorder=5, label="Estimativas x_i")
    plt.scatter([raiz_aprox], [0], color="green", s=80, zorder=6, label=f"Raiz ≈ {raiz_aprox:.6f}")

    plt.title("Método de Newton-Raphson para f(x) = x² - 5")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()


def tabela_newton_raphson(x0: float, tolerancia_pct: float = 1e-4, max_iter: int = 100) -> float:
    print("Função inicial: f(x) = x^2 - 5 | Derivada: f'(x) = 2x\n")
    print(f"{'Iter':>4} | {'xi':>12} | {'f(xi)':>12} | {'df(xi)':>12} | {'x(i+1)':>12} | {'ea (%)':>12}")
    print("-" * 79)

    xi = x0
    estimativas: list[float] = []

    for i in range(1, max_iter + 1):
        fxi = f(xi)
        dfxi = df(xi)

        if dfxi == 0:
            raise ValueError(f"Derivada zero em x = {xi}; não é possível continuar.")

        x_prox = xi - fxi / dfxi
        estimativas.append(x_prox)

        if x_prox == 0:
            erro_str = f"{'---':>12}"
            print(f"{i:4d} | {xi:12.8f} | {fxi:12.8f} | {dfxi:12.8f} | {x_prox:12.8f} | {erro_str}")
            xi = x_prox
            continue

        erro_rel_pct = abs((x_prox - xi) / x_prox) * 100
        print(f"{i:4d} | {xi:12.8f} | {fxi:12.8f} | {dfxi:12.8f} | {x_prox:12.8f} | {erro_rel_pct:12.6f}")

        xi = x_prox

        if erro_rel_pct <= tolerancia_pct:
            plotar_grafico(x0=x0, estimativas=estimativas, raiz_aprox=xi)
            return xi

    raise ValueError("Não convergiu dentro do limite de iterações.")


if __name__ == "__main__":
    raiz = tabela_newton_raphson(x0=3.0, tolerancia_pct=1e-4)
    print(f"\nFunção inicial: f(x) = x^2 - 5")
    print(f"Raiz aproximada: {raiz:.8f} (math.sqrt(5): {math.sqrt(5):.8f})")
