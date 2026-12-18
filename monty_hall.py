"""
Problemi Monty Hall i simuluar me metodën Monte Carlo.

Krahasojmë dy strategji:
- Qëndro te dera e parë
- Ndërro derën pasi prezantuesi hap një derë me dhi
"""

import os
import numpy as np
import matplotlib.pyplot as plt

DOORS = [0, 1, 2]


def play_game(rng, switch):
    """Luan një lojë dhe kthen True nëse lojtari fiton makinën."""
    car = rng.integers(3)      # dera me makinë
    choice = rng.integers(3)   # zgjedhja e parë e lojtarit

    # Prezantuesi hap një derë me dhi: jo derën e lojtarit dhe jo atë me makinë
    host_options = [d for d in DOORS if d != choice and d != car]
    host_opens = rng.choice(host_options)

    if switch:
        # Lojtari kalon te dera e vetme që ka mbetur
        choice = next(d for d in DOORS if d != choice and d != host_opens)

    return choice == car


def simulate(n_games, switch, seed):
    """Luan n lojëra me të njëjtën strategji dhe kthen rezultatet (True/False)."""
    rng = np.random.default_rng(seed)
    return np.array([play_game(rng, switch) for _ in range(n_games)])


def plot_win_rates(stay, switch, path):
    """Grafik me shtylla: përqindja e fitoreve për secilën strategji."""
    rates = [stay.mean(), switch.mean()]

    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(["Qëndro", "Ndërro"], rates, color=["tab:orange", "tab:blue"])
    ax.axhline(1 / 3, color="gray", linestyle="--", linewidth=1)
    ax.axhline(2 / 3, color="gray", linestyle="--", linewidth=1)
    ax.bar_label(bars, labels=[f"{r:.1%}" for r in rates])
    ax.set_ylim(0, 1)
    ax.set_ylabel("Përqindja e fitoreve")
    ax.set_title(f"Monty Hall: {len(stay):,} lojëra për secilën strategji")
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_convergence(stay, switch, path):
    """Tregon si stabilizohet përqindja e fitoreve kur shtohen lojërat."""
    n = np.arange(1, len(stay) + 1)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(n, np.cumsum(stay) / n, color="tab:orange", label="Qëndro")
    ax.plot(n, np.cumsum(switch) / n, color="tab:blue", label="Ndërro")
    ax.axhline(1 / 3, color="tab:orange", linestyle="--", alpha=0.6, label="Teoria: 1/3")
    ax.axhline(2 / 3, color="tab:blue", linestyle="--", alpha=0.6, label="Teoria: 2/3")
    ax.set_xscale("log")
    ax.set_ylim(0, 1)
    ax.set_xlabel("Numri i lojërave (shkallë logaritmike)")
    ax.set_ylabel("Përqindja e fitoreve")
    ax.set_title("Konvergjenca e strategjive")
    ax.legend()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs("images", exist_ok=True)
    n_games = 10_000

    stay = simulate(n_games, switch=False, seed=1)
    switch = simulate(n_games, switch=True, seed=2)

    print(f"Lojëra për secilën strategji: {n_games:,}")
    print(f"Qëndro → fitore: {stay.mean():.2%}   (teoria: 33.33%)")
    print(f"Ndërro → fitore: {switch.mean():.2%}   (teoria: 66.67%)")

    plot_win_rates(stay, switch, "images/monty_hall_win_rates.png")
    plot_convergence(stay, switch, "images/monty_hall_convergence.png")

    print("\nGrafikët u ruajtën në dosjen images/")