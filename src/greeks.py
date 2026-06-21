class Greeks:
    def __init__(self, model, h=1e-4):
        self.model = model
        self.h = h
    def Delta(self, S, K, T, r, sigma, option_type="call"):
        #  measures an option's sensitivity to price changes in the underlying asset
        h = self.h
        V_plus = self.model.price(S + h, K, T, r, sigma, option_type)
        V_minus = self.model.price(S - h, K, T, r, sigma, option_type)
        return (V_plus - V_minus) / (2 * h)

    def Gamma(self, S, K, T, r, sigma, option_type="call"):
        # how an option's delta is expected to change relative to price movements in the underlying asset
        h = self.h
        V_plus = self.model.price(S + h, K, T, r, sigma, option_type)
        V = self.model.price(S, K, T, r, sigma, option_type)
        V_minus = self.model.price(S - h, K, T, r, sigma, option_type)
        return (V_plus - 2 * V + V_minus) / (h ** 2)
    
    def Vega(self, S, K, T, r, sigma, option_type="call"):
        # option's sensitivity to changes in implied volatility
        # indicating how much the option's price is likely to change with a 1% change in implied volatility
        h = 0.0001  # volatility shift
        V_plus = self.model.price(S, K, T, r, sigma + h, option_type)
        V_minus = self.model.price(S, K, T, r, sigma - h, option_type)
        return (V_plus - V_minus) / (2 * h)
    
    def Theta(self, S, K, T, r, sigma, option_type="call"):
        # theta represents the rate of an option's time decay
        h = self.h
        V_plus = self.model.price(S, K, T + h, r, sigma, option_type)
        V_minus = self.model.price(S, K, T - h, r, sigma, option_type)
        return (V_plus - V_minus) / (2 * h)
    
    def Rho(self, S, K, T, r, sigma, option_type="call"):
        # measures the sensitivity of an option's price to changes in interest rates        
        h = 0.0001
        V_plus = self.model.price(S, K, T, r + h, sigma, option_type)
        V_minus = self.model.price(S, K, T, r - h, sigma, option_type)
        return (V_plus - V_minus) / (2 * h)