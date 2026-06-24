import time
import pandas as pd
import matplotlib.pyplot as plt
from src.black_scholes import BlackScholesMerton
from src.binomial_tree import BinomialTree
from src.monte_carlo import MonteCarlo


def model_comparison():
    S0 = 100
    K = 100
    T = 1
    r = 0.05
    sigmas = [0.1, 0.2, 0.3, 0.4]

    # print(S0, type(S0))
    # print(K, type(K))
    # print(T, type(T))
    # print(r, type(r))
    # print(sigmas[0], type(sigmas[0]))

    bsm_prices = []
    bt_prices = []
    mc_prices = []
    results = []
    bsm = BlackScholesMerton()
    bt = BinomialTree()
    mc = MonteCarlo()

    for sigma in sigmas:
        start = time.perf_counter()
        bsm_price = bsm.price(S0, K, T, r, sigma, "call")
        bsm_time = time.perf_counter() - start
        start = time.perf_counter()
        bt_price = bt.price(S0, K, T, r, sigma, "call")
        bt_time = time.perf_counter() - start
        start = time.perf_counter()
        mc_price = mc.price(S0, K, T, r, sigma, "call")
        mc_time = time.perf_counter() - start
        bsm_prices.append(bsm_price)
        bt_prices.append(bt_price)
        mc_prices.append(mc_price)
        results.append(
            {
                "sigma": sigma,
                "BSM Price": bsm_price,
                "BT Price": bt_price,
                "MC Price": mc_price,
                "BT Error": abs(bt_price - bsm_price),
                "MC Error": abs(mc_price - bsm_price),
                "BSM Runtime (s)": bsm_time,
                "BT Runtime (s)": bt_time,
                "MC Runtime (s)": mc_time,
            }
        )

    plt.figure(figsize=(8, 5))
    plt.plot(sigmas, bsm_prices, marker="o", label="Black-Scholes")
    plt.plot(sigmas, bt_prices, marker="o", label="Binomial Tree")
    plt.plot(sigmas, mc_prices, marker="o", label="Monte Carlo")
    plt.xlabel("Volatility (sigma)")
    plt.ylabel("Call Price")
    plt.title("Option Price vs Volatility")
    plt.legend()
    plt.grid(True)
    plt.savefig("results/plots/model_comparison.png")
    plt.close()
    df = pd.DataFrame(results)
    df.to_csv(
        "results/model_comparison.csv",
        index=False
    )
    return df
if __name__ == "__main__":
    print(model_comparison())