import pandas as pd

def preprocess(df):
    df.columns = df.columns.str.lower().str.strip()
    
    # Adjust column names based on dataset structure
    if 'date' not in df.columns:
        df['date'] = pd.to_datetime(df[['year','month']].assign(day=1))
    else:
        df['date'] = pd.to_datetime(df['date'])

    df = df.sort_values('date')
    df = df.fillna(method='ffill')
    
    return df