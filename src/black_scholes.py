import numpy as np
import scipy
from src.PricingModel import PricingModel
class BlackScholesMerton(PricingModel):
    #Assumption: 
    # 1)No divident is paid out during the life of the option
    # 2)There are no transaction costs when buying the option
    # 3)The risk-free rate and volatility of the underlying asset are known and constant.
    # 4)The returns of the underlying asset are normally distributed.

    # Note :only used for european pricing as an american option could be excercised before expiration
    # Theory: We assume stocks follow geometric Brownian motion, dS_t = μ S_t dt + σ S_t dW_t
    # we derive a PDE via Itos lemma with no arbitrage that gives risk free returns (delta hedging, to remove dW_t):
    #   ∂V/∂t + (1/2)σ²S² ∂²V/∂S² + rS ∂V/∂S - rV = 0
    # Solving this PDE (BSM) with european call/put boundary we get our call and put price. 
    def N(x):
        return scipy.stats.norm.cdf(x)
    def call_price(S0, K, T, r, sigma):
        d1 = ((np.log(S0/K)) + (r + (sigma*sigma)/2 )*T)/ (sigma* np.sqrt(T))
        d2 = d1 - sigma*np.sqrt(T)
        return S0*BlackScholesMerton.N(d1) - K*np.exp(-1*r*T)*BlackScholesMerton.N(d2)
    def put_price(S0, K, T, r, sigma):
        d1 = ((np.log(S0/K)) + (r + (sigma*sigma)/2 )*T)/ (sigma* np.sqrt(T))
        d2 = d1 - sigma*np.sqrt(T)
        return -1*S0*BlackScholesMerton.N(-1*d1) + K*np.exp(-1*r*T)*BlackScholesMerton.N(-1*d2)
    def price(self, S0, K, T, r, sigma, option_type="call"):
        # print("price():", sigma, type(sigma))

        if option_type == "call":
            return BlackScholesMerton.call_price(S0, K, T, r, sigma)
        else:
            return BlackScholesMerton.put_price(S0, K, T, r, sigma)
#print("Hi")
# In Hull reread: boundary derivation for call/put price, Itos substitution for derivation of BSM (in hull?), revise PDE basics.    