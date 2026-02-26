def create_features(df):

    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['quarter'] = df['date'].dt.quarter
    
    df['lag_1'] = df['sales'].shift(1)
    df['lag_3'] = df['sales'].shift(3)
    df['lag_6'] = df['sales'].shift(6)
    df['rolling_mean_3'] = df['sales'].rolling(3).mean()
    
    return df