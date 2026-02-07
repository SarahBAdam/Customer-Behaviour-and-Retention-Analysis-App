import pandas as pd

def churn_summary(df):
    churn_rate = df[df['churn'] == 'Yes'].shape[0] / df.shape[0]
    return churn_rate
