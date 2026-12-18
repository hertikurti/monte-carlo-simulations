"""
Vlerësimi i numrit π me metodën Monte Carlo.

Hedhim pika të rastësishme në katrorin [-1, 1] x [-1, 1]
dhe numërojmë sa bien brenda rrethit me rreze 1.
Raporti i tyre është afërsisht π/4.
"""

import os
import numpy as np
import matplotlib.pyplot as plt


def generate_points(n_points, seed=42):
    """Gjeneron n pika të rastësishme dhe tregon cilat janë brenda rrethit."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, n_points)
    y = rng.uniform(-1, 1, n_points)
    inside = x**2 + y**2 <= 1
    return x, y, inside


def estimate_pi(inside):
    """π ≈ 4 * (pikat brenda / të gjitha pikat)"""
    return 4 * inside.mean()


def plot_points(x, y, inside, pi_estimate, path):
    """Vizatón pikat: blu brenda rrethit, portokalli jashtë tij."""
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.scatter(x[inside], y[inside], s=1, color="tab:blue", label="Brenda rrethit")
    ax.scatter(x[~inside], y[~inside], s=1, color="tab:orange", label="Jashtë rrethit")
    ax.set_aspect("equal")
    ax.set_title(f"{len(x):,} pika → π ≈ {pi_estimate:.4f}")
    ax.legend(loc="upper right", markerscale=8)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_convergence(inside, path):
    """Tregon si vlerësimi i afrohet π kur shtohen pikat."""
    n = np.arange(1, len(inside) + 1)
    running_estimate = 4 * np.cumsum(inside) / n

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(n, running_estimate, label="Vlerësimi")
    ax.axhline(np.pi, color="red", linestyle="--", label="π e vërtetë")
    ax.set_xscale("log")
    ax.set_xlabel("Numri i pikave (shkallë logaritmike)")
    ax.set_ylabel("Vlerësimi i π")
    ax.set_title("Konvergjenca e vlerësimit Monte Carlo")
    ax.legend()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs("images", exist_ok=True)

    # Shohim si ndryshon saktësia me numrin e pikave
    for n in [100, 1_000, 10_000, 100_000, 1_000_000]:
        _, _, inside = generate_points(n)
        pi_hat = estimate_pi(inside)
        error = abs(pi_hat - np.pi)
        print(f"n = {n:>9,}  →  π ≈ {pi_hat:.5f}   (gabimi: {error:.5f})")

    # Grafikët
    x, y, inside = generate_points(5_000)
    plot_points(x, y, inside, estimate_pi(inside), "images/pi_points.png")

    _, _, inside_big = generate_points(100_000)
    plot_convergence(inside_big, "images/pi_convergence.png")

    print("\nGrafikët u ruajtën në dosjen images/")