import pandas as pd

def load_schemes():
    df = pd.read_csv("data\central_gov_schemes_india.csv")
    return df 