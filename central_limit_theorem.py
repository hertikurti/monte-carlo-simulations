"""
Teorema Qendrore Limite e simuluar me metodën Monte Carlo.

Nga një shpërndarje çfarëdo marrim mostra me madhësi n dhe llogarisim mesataren.
Kur n rritet, mesataret ndjekin shpërndarjen normale N(μ, σ/√n),
pavarësisht formës së shpërndarjes fillestare.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

N_REPEATS = 10_000            # sa mostra marrim për çdo n
SAMPLE_SIZES = [1, 2, 5, 30]  # madhësitë e mostrave që krahasojmë


def sample_means(sampler, n, rng):
    """Merr N_REPEATS mostra me madhësi n dhe kthen mesataren e secilës."""
    samples = sampler(rng, (N_REPEATS, n))
    return samples.mean(axis=1)


def normal_pdf(x, mu, sigma):
    """Dendësia e shpërndarjes normale (kurba e kambanës)."""
    return np.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * np.sqrt(2 * np.pi))


def run_experiment(name, sampler, mu, sigma, path, seed=42):
    """Simulon TQL për një shpërndarje, printon tabelën dhe ruan grafikun."""
    rng = np.random.default_rng(seed)
    fig, axes = plt.subplots(1, len(SAMPLE_SIZES), figsize=(16, 4))

    print(f"\n{name}  (μ = {mu:.4f}, σ = {sigma:.4f})")
    print(f"{'n':>4}  {'mesatarja':>10}  {'dev. std':>10}  {'teoria σ/√n':>12}")

    for ax, n in zip(axes, SAMPLE_SIZES):
        means = sample_means(sampler, n, rng)
        theoretical_sd = sigma / np.sqrt(n)

        print(f"{n:>4}  {means.mean():>10.4f}  {means.std():>10.4f}  {theoretical_sd:>12.4f}")

        ax.hist(means, bins=50, density=True, alpha=0.7, color="tab:blue")
        x = np.linspace(means.min(), means.max(), 300)
        ax.plot(x, normal_pdf(x, mu, theoretical_sd), color="red", label="Normale (teoria)")
        ax.set_title(f"n = {n}")
        ax.set_yticks([])

    axes[0].legend(loc="upper right")
    fig.suptitle(f"Teorema Qendrore Limite: {name}", fontsize=14)
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs("images", exist_ok=True)

    # Eksponenciale: shumë e anuar, μ = 1, σ = 1
    run_experiment(
        "Shpërndarja eksponenciale",
        sampler=lambda rng, size: rng.exponential(1.0, size),
        mu=1.0,
        sigma=1.0,
        path="images/clt_exponential.png",
    )

    # Uniforme në [0, 1]: e sheshtë, μ = 0.5, σ = 1/√12
    run_experiment(
        "Shpërndarja uniforme",
        sampler=lambda rng, size: rng.uniform(0, 1, size),
        mu=0.5,
        sigma=1 / np.sqrt(12),
        path="images/clt_uniform.png",
    )

    print("\nGrafikët u ruajtën në dosjen images/")