import pandas as pd
import matplotlib.pyplot as plt

from src.black_scholes import BlackScholesMerton
from src.binomial_tree import BinomialTree
from src.monte_carlo import MonteCarlo


def convergence_analysis():
    S0 = 100
    K = 100
    T = 1
    r = 0.05
    sigma = 0.2
    bs = BlackScholesMerton()
    mc = MonteCarlo()
    bs_price = bs.price(S0, K, T, r, sigma)
    tree_steps = [10, 25, 50, 100, 250, 500, 1000]
    mc_paths = [100, 500, 1000, 2000, 5000, 10000]
    bt_prices = []
    mc_prices = []
    rows = []
    for n in tree_steps:
        price = BinomialTree.binomial_option_pricing(S0, K, T, r, sigma, n)
        bt_prices.append(price)
        rows.append({
            "Method": "Binomial Tree",
            "Parameter": n,
            "Price": price,
            "Error": abs(price - bs_price)
        })
    for N in mc_paths:
        price = mc.price(S0, K, T, r, sigma, N=N)
        mc_prices.append(price)
        rows.append({
            "Method": "Monte Carlo",
            "Parameter": N,
            "Price": price,
            "Error": abs(price - bs_price)
        })
    plt.figure(figsize=(8,5))
    plt.plot(
        tree_steps,
        bt_prices,
        marker="o",
        label="Binomial Tree"
    )
    plt.axhline(
        bs_price,
        linestyle="--",
        color="black",
        label="Black-Scholes"
    )
    plt.xlabel("Tree Steps")
    plt.ylabel("Option Price")
    plt.title("Binomial Tree Convergence")
    plt.legend()
    plt.grid(True)
    plt.savefig(
        "results/plots/binomial_convergence.png"
    )
    plt.close()
    plt.figure(figsize=(8,5))
    plt.plot(
        mc_paths,
        mc_prices,
        marker="o",
        label="Monte Carlo"
    )
    plt.axhline(
        bs_price,
        linestyle="--",
        color="black",
        label="Black-Scholes"
    )
    plt.xlabel("Simulation Paths")
    plt.ylabel("Option Price")
    plt.title("Monte Carlo Convergence")
    plt.legend()
    plt.grid(True)
    plt.savefig(
        "results/plots/monte_carlo_convergence.png"
    )
    plt.close()
    df = pd.DataFrame(rows)
    df.to_csv(
        "results/convergence_analysis.csv",
        index=False
    )
    return df

if __name__ == "__main__":
    print(convergence_analysis())