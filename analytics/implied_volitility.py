# from src.black_scholes import BlackScholesMerton
from src.black_scholes import BlackScholesMerton
from src.implied_vol import Implied_Vol
from data.clean_data import load_and_clean_data

def compute_IV():
    bsm = BlackScholesMerton()
    iv_solver = Implied_Vol(bsm)
    df = load_and_clean_data()
    print(df.head())

    r = 0.06
    ivs = []

    for _, row in df.iterrows():
        S = row["UNDERLYING VALUE"]
        K = row["STRIKE"]
        T = row["T"]
        market_price = row["LTP"]
        option_type = row["option_type"]
        iv = iv_solver.Imp_Vol(
            market_price,
            S,
            K,
            T,
            r,
            option_type
        )
        ivs.append(iv)

    df["IV"] = ivs
    df = df[
        (df["IV"] > 0.01)
        &
        (df["IV"] < 3.0)
    ]
    return df