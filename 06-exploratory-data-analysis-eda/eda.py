from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parent

def training():
    data=pd.read_csv(ROOT/"data/train.csv", dtype={"order_id":str,"customer_id":str})
    assert data["order_id"].is_unique and data["customer_id"].is_unique
    assert len(data)==12
    assert pd.to_datetime(data["label_available"]).max()<pd.Timestamp("2026-01-20")
    assert set(data["late"]) <= {0,1}
    return data

def wilson(successes,total):
    from math import sqrt
    z=1.96
    p=successes/total
    denominator=1+z*z/total
    center=(p+z*z/(2*total))/denominator
    radius=z*sqrt(p*(1-p)/total+z*z/(4*total*total))/denominator
    return center-radius,center+radius
