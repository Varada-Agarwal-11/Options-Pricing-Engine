import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from src.black_scholes import BlackScholesMerton

def volatility_surface():
    S0 = 100
    K = 100
    r = 0.05
    sigmas = np.linspace(0.05, 0.6, 25)
    maturities = np.linspace(0.1, 2.0, 25)
    SIGMA, T = np.meshgrid(
        sigmas,
        maturities
    )
    PRICE = np.zeros(SIGMA.shape)
    bsm = BlackScholesMerton()
    for i in range(T.shape[0]):
        for j in range(T.shape[1]):
            PRICE[i, j] = bsm.price(
                S0,
                K,
                T[i, j],
                r,
                SIGMA[i, j],
                "call"
            )
    fig = plt.figure(figsize=(10,7))
    ax = fig.add_subplot( 111,projection="3d")
    surface = ax.plot_surface(SIGMA, T, PRICE, cmap="viridis")
    ax.set_xlabel("Volatility")
    ax.set_ylabel("Maturity")
    ax.set_zlabel("Call Price")
    ax.set_title("Black-Scholes Volatility Surface")
    fig.colorbar( surface, shrink=0.5)
    plt.savefig( "results/plots/volatility_surface.png" )
    plt.close()

if __name__ == "__main__":
    volatility_surface()