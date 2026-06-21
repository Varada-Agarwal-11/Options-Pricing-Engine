from analytics.implied_volitility import compute_IV
import matplotlib.pyplot as plt

def plot_IV_smile():
    df = compute_IV()
    calls = df[
        df["option_type"] == "call"
    ].copy()

    calls = calls.sort_values("STRIKE")

    plt.figure(figsize=(10,6))

    plt.plot(
        calls["STRIKE"],
        calls["IV"],
        marker="o"
    )

    plt.xlabel("Strike")
    plt.ylabel("Implied Volatility")
    plt.title("NIFTY Volatility Smile")

    plt.grid(True)
    plt.show()
    plt.savefig("iv_smile.png")
    
if __name__ == "__main__":
    plot_IV_smile()