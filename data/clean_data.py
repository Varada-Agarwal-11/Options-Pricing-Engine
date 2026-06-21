import pandas as pd
import numpy as np

def load_and_clean_data(csv_path=r"data/Nifty_options.csv"):
    df = pd.read_csv(csv_path, skipinitialspace=True)

    # ---------------------------
    # 1. Clean column names
    # ---------------------------
    df.columns = (
        df.columns
        .str.replace("\n", " ", regex=False)
        .str.replace("\r", " ", regex=False)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )

    # ---------------------------
    # 2. Standardize missing values
    # ---------------------------
    df = df.replace(["-", " - ", ""], np.nan)

    # ---------------------------
    # 3. Fix numeric columns
    # ---------------------------
    numeric_cols = [
        "LTP",
        "OPEN",
        "HIGH",
        "LOW",
        "OPEN INTEREST",
        "UNDERLYING VALUE",
        "STRIKE",
        "VOLUME (Contracts)",
        "VALUE (₹ Crores)"
    ]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace(",", "", regex=False)
                .str.strip()
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # ---------------------------
    # 4. Expiry date parsing
    # ---------------------------
    df["EXPIRY DATE"] = pd.to_datetime(
        df["EXPIRY DATE"],
        format="%d-%b-%Y",
        errors="coerce"
    )

    # ---------------------------
    # 5. Time to expiry
    # ---------------------------
    valuation_date = pd.Timestamp.today().normalize()

    df["T"] = (df["EXPIRY DATE"] - valuation_date).dt.days / 365.0

    # Remove expired / invalid rows
    df = df[df["T"] > 0]

    # ---------------------------
    # 6. Option type cleanup
    # ---------------------------
    df["option_type"] = df["OPTION TYPE"].str.lower().str.strip()

    # ---------------------------
    # 7. Filtering (safe version)
    # ---------------------------
    df = df[
        (df["LTP"] > 0) &
        (df["OPEN INTEREST"].fillna(0) > 100) &
        (df["VOLUME (Contracts)"].fillna(0) > 100)
    ]

    # ---------------------------
    # 8. Final cleanup
    # ---------------------------
    df = df.dropna(subset=["STRIKE", "LTP", "EXPIRY DATE"])

    return df.reset_index(drop=True)

# import pandas as pd

# def load_and_clean_data(csv_path=r"data\Nifty_options.csv"):
#     df = pd.read_csv(csv_path)
#     # Clean column names
#     df.columns = (
#         df.columns
#         .str.strip()
#         .str.replace("\n", " ", regex=False)
#         .str.replace(r"\s+", " ", regex=True)
#     )
#     # Numeric columns
#     numeric_cols = [
#         "LTP",
#         "OPEN",
#         "HIGH",
#         "LOW",
#         "OPEN INTEREST",
#         "UNDERLYING VALUE"
#     ]
#     for col in numeric_cols:
#         df[col] = (
#             df[col]
#             .astype(str)
#             .str.replace(",", "", regex=False)
#             .astype(float)
#         )
#     # Expiry date
#     df["EXPIRY DATE"] = pd.to_datetime(
#         df["EXPIRY DATE"],
#         format="%d-%b-%y"
#     )

#     # Time to expiry
#     valuation_date = pd.Timestamp.today().normalize()

#     df["T"] = (
#         df["EXPIRY DATE"] - valuation_date
#     ).dt.days / 365.0

#     df = df[df["T"] > 0]

#     # Call / Put
#     df["option_type"] = (
#         df["OPTION TYPE"]
#         .str.lower()
#     )
#     df = df[
#         (df["VOLUME (Contracts)"] > 100)
#         &
#         (df["OPEN INTEREST"] > 100)
#     ]
#     df = df[df["LTP"] > 0]
#     return df