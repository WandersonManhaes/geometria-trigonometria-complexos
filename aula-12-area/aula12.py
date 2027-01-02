"""Aula 12 - Introdução ao conceito de área: confere os exemplos e as questões e gera as figuras."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp


def confere(nome, obtido, esperado):
    """Mostra o resultado e interrompe se ele não coincidir com o do texto."""
    if isinstance(obtido, float) or isinstance(esperado, float):
        ok = abs(obtido - esperado) < 1e-9
    else:
        ok = obtido == esperado or sp.simplify(obtido - esperado) == 0
    print(f"{nome}: {'ok' if esperado is True else esperado}")
    assert ok, f"{nome}: obtido {obtido}, esperado {esperado}"


def dist(p, q):
    return float(np.hypot(*np.subtract(p, q)))


def corta(p, u, q, v):
    """Encontro das retas p + a u e q + b v."""
    p, u, q, v = [np.array(k, float) for k in (p, u, q, v)]
    return p + np.linalg.solve(np.column_stack([u, -v]), q - p)[0] * u


def medio(p, q):
    return (np.array(p, float) + np.array(q, float)) / 2


def pe(p, a, b):
    """Pé da perpendicular baixada de p à reta ab."""
    a, u = np.array(a, float), np.subtract(b, a)
    return a + (np.subtract(p, a) @ u) / (u @ u) * u


def gira(u):
    return np.array([-u[1], u[0]], float)


def ang(p, v, q):
    """Medida do ângulo pvq, em graus."""
    a, b = np.subtract(p, v), np.subtract(q, v)
    return float(np.degrees(np.arctan2(abs(a[0] * b[1] - a[1] * b[0]), a @ b)))


def circuncentro(A, B, C):
    return corta(medio(A, B), gira(np.subtract(B, A)), medio(B, C), gira(np.subtract(C, B)))


def triangulo(a, b, c):
    """Vértices de um triângulo com lados a, b e c."""
    x = (b * b + c * c - a * a) / (2 * c)
    return np.zeros(2), np.array([c, 0.0]), np.array([x, (b * b - x * x) ** 0.5])


def area(*P):
    """Área de um polígono pelos vértices, em ordem."""
    x, y = np.array(P, float).T
    return abs(float(x @ np.roll(y, -1) - y @ np.roll(x, -1))) / 2


def heron(a, b, c):
    p = sp.Rational(a + b + c, 2)
    return sp.sqrt(p * (p - a) * (p - b) * (p - c))


def perto(x, y):
    return bool(np.allclose(np.array(x, float), np.array(y, float)))


print("--- Teoremas, testados em figuras sorteadas ---")
s = np.random.default_rng(12)
nomes = ("Teorema 2", "Teorema 3", "Proposição 1", "Teorema 4", "Teorema 5", "Teorema 6", "Questão 10", "Questão 11", "Questão 12")
ok = dict.fromkeys(nomes, True)
for _ in range(500):
    b, c = s.uniform(1, 9, 2)
    a = abs(b - c) + s.uniform(0.05, 0.95) * (b + c - abs(b - c))
    A, B, C = triangulo(a, b, c)
    S, p = area(A, B, C), (a + b + c) / 2
    ok["Teorema 2"] &= perto(S, a * dist(A, pe(A, B, C)) / 2)
    x0, B1, b1, h = s.uniform(1, 9, 4)
    ok["Teorema 3"] &= perto(area((0, 0), (B1, 0), (x0 + b1, h), (x0, h)), (B1 + b1) * h / 2)
    t, u = s.uniform(0.1, 1, 2)
    ok["Proposição 1"] &= perto(area(A, A + t * (B - A), A + u * (C - A)), t * u * S)
    ok["Teorema 4"] &= perto(area(x0 * A, x0 * B, x0 * C), x0**2 * S)
    ok["Teorema 5"] &= perto(S, (p * (p - a) * (p - b) * (p - c)) ** 0.5)
    I = (a * A + b * B + c * C) / (2 * p)
    ok["Teorema 6"] &= perto([p * dist(I, pe(I, A, B)), a * b * c / (4 * dist(circuncentro(A, B, C), A))], [S, S])
    G = (A + B + C) / 3
    ok["Questão 10"] &= perto([area(G, v, medio(v, w)) for v in (A, B, C) for w in (A, B, C) if v is not w], [S / 6] * 6)
    E = [np.zeros(2), np.array([a, 0]), np.array([a / 2, a * 3**0.5 / 2])]
    w = s.dirichlet([1, 1, 1])
    X = sum(k * v for k, v in zip(w, E))
    ok["Questão 11"] &= perto(sum(dist(X, pe(X, E[k], E[k - 1])) for k in range(3)), a * 3**0.5 / 2)
    ok["Questão 12"] &= bool(S <= (p * (p - a)) ** 0.5 * a / 2 + 1e-9)
for nome, r in ok.items():
    confere(nome, bool(r), True)

print("\n--- Exemplos ---")
R = sp.Rational
confere("1", R(147, 10) / R(35, 100) ** 2, 120)
confere("2, área", heron(13, 14, 15), 84)
confere("2, R", R(13 * 14 * 15, 4 * 84), R(65, 8))
confere("4", perto(area((0, 0), (11, 0), (8, 4), (3, 4)), 32) and dist((0, 0), (3, 4)) == 5, True)
confere("5", R(60, 13) * 13 / 2, 30)
A, B, C = np.array([2, 10]), np.array([0, 0]), np.array([12, 0])
D = B + (C - B) * 2 / 3
confere("6", perto([area(A, B, C), area(A, B, medio(A, D))], [60, 20]), True)
confere("7", (R(2, 5) ** 2 * 75, 75 - R(2, 5) ** 2 * 75) == (12, 63), True)
confere("9", (heron(7, 15, 20), heron(20, 13, 21)) == (42, 126), True)

print("\n--- Questões ---")
confere("2", (R(14 * 9, 2), R(16 * 7, 2), R(12 * 16, 2)) == (63, 56, 96), True)
confere("3", R(11, 10) * R(9, 10), R(99, 100))
S = heron(7, 8, 9)
confere("5, área", S, 12 * sp.sqrt(5))
confere("5, altura", 2 * S / 9, 8 * sp.sqrt(5) / 3)
confere("5, r", S / 12, sp.sqrt(5))
confere("5, R", 7 * 8 * 9 / (4 * S), 21 * sp.sqrt(5) / 10)
confere("6", perto(dist(corta((0, 0), (1, 1), (6, 0), (-6, 12)), (0, 0)), 4 * 2**0.5), True)
A, B, C, D = [np.array(k, float) for k in ((0, 0), (8, 0), (10, 6), (2, 6))]
M = medio(C, D)
E = corta(A, M - A, B, D - B)
confere("7", perto([area(A, B, C, D), area(A, B, D), area(A, D, E), area(D, E, M), area(B, C, M, E)], [48, 24, 8, 4, 20]), True)
A, B, C, D = [np.array(k, float) for k in ((0, 0), (10, 0), (6, 14), (2, 14))]
O = corta(A, C - A, B, D - B)
confere("8", perto([area(A, B, C, D), area(C, D, O), area(A, B, O), area(A, O, D), area(B, C, O)], [98, 8, 50, 20, 20]), True)
confere("9", R(240 * 2500, 10**4), 60)

AZUL, VERM, VERDE, LARANJA = "tab:blue", "tab:red", "tab:green", "tab:orange"


def linha(ax, *pontos, cor=AZUL, **kw):
    ax.plot(*zip(*pontos), **{"color": cor, "lw": 2, **kw})


def arco(ax, p, v, q, r, cor, n=1):
    """Marca o ângulo pvq com n arcos."""
    a, b = [np.arctan2(*np.subtract(k, v)[::-1]) for k in (p, q)]
    if (b - a) % (2 * np.pi) > np.pi:
        a, b = b, a
    t = np.linspace(a, a + (b - a) % (2 * np.pi), 60)
    for k in range(n):
        ax.plot(v[0] + (r + 0.13 * k) * np.cos(t), v[1] + (r + 0.13 * k) * np.sin(t), color=cor, lw=2)


def marca(ax, p, q, n):
    """n tracinhos no meio do segmento pq."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    for k in range(n):
        c = (p + q) / 2 + u * 0.13 * (k - (n - 1) / 2)
        v = np.array([-u[1], u[0]]) * 0.14
        ax.plot(*zip(c - v, c + v), color="black", lw=1.6)


def nomeia(ax, p, nome, dx, dy):
    ax.plot(*p, "o", color="black", ms=5, zorder=4)
    ax.annotate(nome, p, textcoords="offset points", xytext=(dx, dy), ha="center", va="center", fontsize=12)


def acaba(fig, eixos):
    for ax in eixos:
        ax.set_aspect("equal")
        ax.axis("off")
        ax.margins(0.09)
    fig.tight_layout()


def reto(ax, v, p, q, t=0.24):
    """Marca o ângulo reto pvq."""
    v = np.array(v, float)
    a, b = [np.subtract(k, v) / dist(k, v) * t for k in (p, q)]
    linha(ax, v + a, v + a + b, v + b, cor="black", lw=1.2)


def circulo(ax, c, r, **kw):
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(c[0] + r * np.cos(t), c[1] + r * np.sin(t), **{"color": "gray", "lw": 1.6, **kw})


def letras(ax, itens):
    for p, k, dx, dy in itens:
        nomeia(ax, p, k, dx, dy)


# Figura 1: o retângulo entre duas malhas
fig1, eixos = plt.subplots(1, 2, figsize=(13, 4.8))
b, h = 7.3, 4.4
for ax, p, q, cor, t in ((eixos[0], 7, 4, VERDE, "dentro: pq quadradinhos"), (eixos[1], 8, 5, LARANJA, "cobrem: (p + 1)(q + 1) quadradinhos")):
    ax.add_patch(plt.Rectangle((0, 0), p, q, color=cor, alpha=0.25))
    for k in range(p + 1):
        linha(ax, (k, 0), (k, q), cor=cor, lw=1)
    for k in range(q + 1):
        linha(ax, (0, k), (p, k), cor=cor, lw=1)
    linha(ax, (0, 0), (b, 0), (b, h), (0, h), (0, 0), lw=3)
    ax.text(b / 2, -0.45, "b", fontsize=15, style="italic", ha="center")
    ax.text(-0.4, h / 2, "h", fontsize=15, style="italic", ha="center")
    ax.set_title(t, fontsize=13)
    ax.set(xlim=(-0.8, 8.4), ylim=(-0.8, 5.3))
acaba(fig1, eixos)

# Figura 2: mesma base, mesma altura
fig2, ax = plt.subplots(figsize=(11, 4))
B, C = np.array([3.0, 0]), np.array([7.0, 0])
linha(ax, (-0.5, 3), (12, 3), cor="gray", lw=1.4, ls="--")
linha(ax, (-0.5, 0), (12, 0), cor="gray", lw=1.4, ls="--")
for x, n, cor in ((1, "$A_1$", VERDE), (5, "$A_2$", AZUL), (10.5, "$A_3$", LARANJA)):
    ax.fill(*np.array([(x, 3), B, C]).T, color=cor, alpha=0.2)
    linha(ax, B, (x, 3), C, cor=cor)
    nomeia(ax, (x, 3), n, 0, 14)
linha(ax, B, C, cor="black", lw=3)
letras(ax, ((B, "B", 0, -14), (C, "C", 0, -14)))
acaba(fig2, (ax,))

# Figura 3: razão 3, área 9
fig3, ax = plt.subplots(figsize=(10, 4.6))
u, v = np.array([1.5, 0]), np.array([0.5, 1.2])
orig = np.array([-3.0, 0])
ax.fill(*np.array([orig, orig + u, orig + v]).T, color=VERM, alpha=0.35)
linha(ax, orig, orig + u, orig + v, orig, cor=VERM)
for i in range(3):
    for j in range(3 - i):
        P = i * u + j * v
        ax.fill(*np.array([P, P + u, P + v]).T, color=AZUL, alpha=0.35)
        linha(ax, P, P + u, P + v, P, lw=1.5)
        if i + j < 2:
            ax.fill(*np.array([P + u, P + v, P + u + v]).T, color=AZUL, alpha=0.12)
ax.text(*(orig + u / 2 + (0, -0.35)), "lado 1, área 1", ha="center", color=VERM, fontsize=12)
ax.text(*(1.5 * u + (0, -0.35)), "lado 3, área 9", ha="center", color=AZUL, fontsize=12)
acaba(fig3, (ax,))

# Figura 4: Pitágoras por áreas
fig4, ax = plt.subplots(figsize=(6.4, 6.4))
b, c = 4, 3
Q = [np.array(k, float) for k in ((0, 0), (7, 0), (7, 7), (0, 7))]
P = [np.array(k, float) for k in ((c, 0), (7, c), (b, 7), (0, b))]
for k in range(4):
    ax.fill(*np.array([P[k - 1], Q[k], P[k]]).T, color=AZUL, alpha=0.3)
    reto(ax, Q[k], P[k - 1], P[k], 0.3)
    m = medio(P[k - 1], P[k])
    ax.text(*(m + (np.array([3.5, 3.5]) - m) * 0.12), "a", fontsize=16, style="italic", color=VERM, ha="center", va="center")
    for z, n in ((medio(Q[k], P[k]), "c"), (medio(P[k - 1], Q[k]), "b")):
        fora = z + 0.35 * np.round((z - 3.5) / 3.5 * (abs(z - 3.5) > 3.4))
        ax.text(*fora, n, fontsize=16, style="italic", ha="center", va="center")
ax.fill(*np.array(P).T, color=VERM, alpha=0.15)
linha(ax, *Q, Q[0])
linha(ax, *P, P[0], cor=VERM, lw=2.5)
ax.text(3.5, 3.5, "a²", fontsize=22, color=VERM, ha="center", va="center")
acaba(fig4, (ax,))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
