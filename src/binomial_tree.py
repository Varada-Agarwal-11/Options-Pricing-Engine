import numpy as np
import scipy
from src.PricingModel import PricingModel
class BinomialTree(PricingModel):
    def binomial_option_pricing(S0, K,T, r, sigma, n,option_type="call"):
        delta_t = T / n
        u = np.exp(sigma * np.sqrt(delta_t))
        d = 1 / u
        p = (np.exp(r * delta_t) - d) / (u - d)
        dsct = np.exp(-r * delta_t)
        prices = np.zeros(n + 1)
        for i in range(n + 1):
            prices[i] = S0 * (u ** (n - i)) * (d ** i)#ending nodes to back propogate from
        option_values = np.zeros(n + 1)
        for i in range(n + 1):
            if option_type == 'call':
                option_values[i] = max(0, prices[i] - K)
            elif option_type == 'put':
                option_values[i] = max(0, K - prices[i])
        for step in range(n - 1, -1, -1):
            for i in range(step + 1):
                exp_val = dsct * (p * option_values[i] + (1 - p) * option_values[i + 1])#backpropogating to exoected value (upper triangle matrix)
                option_values[i] = exp_val
        return option_values[0]#O(n^2) can it not be optimized to O(N)? binomial sum? OOOOOOOOH!!!


    def price(self, S0, K, T, r, sigma, option_type="call"):
        n = 100
        return BinomialTree.binomial_option_pricing(S0, K,T, r, sigma, n,option_type)
    def binomial_optimized(S0, K,T, r, sigma, n,option_type="call"):#O(n)
        dt = T / n
        u = np.exp(sigma * np.sqrt(dt))
        d = 1.0 / u
        p = (np.exp(r * dt) - d) / (u - d)
        disc = np.exp(-r * T)
        S = S0 * (u ** n)
        prob = p ** n
        value = 0.0
        for i in range(n + 1):
            if option_type == "call":
                payoff = max(S - K, 0.0)
            else:
                payoff = max(K - S, 0.0)
            value += prob * payoff
            if i < n:
                S *= d / u
                prob *= ((n - i) / (i + 1)) * ((1 - p) / p)
        return disc * value