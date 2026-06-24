import streamlit as st
import pandas as pd

from src.black_scholes import BlackScholesMerton
from src.binomial_tree import BinomialTree
from src.monte_carlo import MonteCarlo

st.set_page_config(
page_title="Options Pricing Engine",
page_icon="📈",
layout="wide"
)

st.title("Options Pricing Engine")

model = st.sidebar.selectbox(
"Pricing Model",
["Black-Scholes", "Binomial Tree", "Monte Carlo"]
)

option_type = st.sidebar.selectbox(
"Option Type",
["call", "put"]
)

S0 = st.sidebar.number_input(
"Spot Price",
value=100.0
)

K = st.sidebar.number_input(
"Strike Price",
value=100.0
)

T = st.sidebar.number_input(
"Time to Maturity (Years)",
value=1.0
)

r = st.sidebar.number_input(
"Risk-Free Rate",
value=0.05,
format="%.4f"
)

sigma = st.sidebar.number_input(
"Volatility",
value=0.20,
format="%.4f"
)

if st.button("Calculate Price"):

    if model == "Black-Scholes":
        engine = BlackScholesMerton()

    elif model == "Binomial Tree":
        engine = BinomialTree()

    else:
        engine = MonteCarlo()

    price = engine.price(
        S0,
        K,
        T,
        r,
        sigma,
        option_type
    )

    st.metric(
        "Option Price",
        f"{price:.4f}"
    )
