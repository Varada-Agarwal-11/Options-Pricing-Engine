import numpy as np
import scipy
from src.greeks import Greeks
class Implied_Vol:
    def __init__(self, model):
        self.model = model
    def Raphson_upd(self, C_mkt, S0, K, T, r, sigma, option_type):
        C_pred = self.model.price(S0, K, T, r, sigma, option_type)
        greeks = Greeks(self.model)
        vega = greeks.Vega(S0, K, T, r, sigma, option_type)
        new_sigma = (sigma - (C_pred-C_mkt)/vega)
        if((vega>1e-4) and (np.abs(new_sigma - sigma) <0.2)):
            return new_sigma, sigma
        else : #bisection method
            low = sigma/2
            high = sigma *1.5
            mid = sigma
            f_mid = (self.model.price(S0, K, T, r, sigma, option_type) - C_mkt)
            f_low = (self.model.price(S0, K, T, r, low, option_type) - C_mkt)
            if f_low * f_mid < 0:
                return (low+ mid)/2, sigma
            else:
                return (mid+ high)/2, sigma
    def Imp_Vol(self, C_mkt, S0, K, T, r, option_type, eps= 1e-4):
        old_sigma = 0.2
        diff = 0.2
        new_sigma =0.2
        while(diff >eps):
            new_sigma, old_sigma = Implied_Vol.Raphson_upd(self, C_mkt, S0, K, T, r, old_sigma, option_type)
            diff = np.abs(new_sigma - old_sigma)
        return new_sigma
        