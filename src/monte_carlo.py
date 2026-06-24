import numpy as np
from src.PricingModel import PricingModel
class MonteCarlo(PricingModel):
    def iter(St, dt, r, sigma, Z):
        return St * np.exp((r - 0.5*sigma*sigma)*dt + sigma*np.sqrt(dt)*Z)
    def do_iters(S0, T, r, sigma):
        dt = T/252
        St = S0
        Z = np.random.standard_normal(252)
        for i in range(0,252):
            St = MonteCarlo.iter(St, dt, r, sigma, Z[i])
        return St
    def avg_exp(S0, K, T, r, sigma, N=10000, option_type="call"):
        sum =0
        for _ in range(N):
            St = MonteCarlo.do_iters(S0, T, r, sigma)
            if option_type == "call":
                sum+= max(St - K, 0)
            else :
                sum += max(K-St, 0)
        sum /= N #expected payoff
        return sum
    # def price(self, S0, K, T, r, sigma, option_type="call"):
    #     payoff = MonteCarlo.avg_exp(S0, K, T, r, sigma,10000, option_type)
    #     price = np.exp(-r * T)*payoff
    #     return price
    def price(self, S0, K, T, r, sigma, option_type="call", N=10000):
        payoff = MonteCarlo.avg_exp(S0, K, T, r, sigma, N, option_type)
        return np.exp(-r*T) * payoff
        