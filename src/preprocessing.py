import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def prepare_rfm_features(df, columns_to_process):
    """
    Funkcija vrši log-transformaciju asimetričnih kolona i standardizaciju.
    
    Args:
        df (pd.DataFrame): Originalni podaci.
        columns_to_process (list): Lista svih varijacija (R, F, M).
        
    Returns:
        pd.DataFrame: Novi DataFrame sa skaliranim podacima.
    """
    df_scaled = df.copy()
    
    for col in columns_to_process:
        # 1. Provera asimetrije (Skewness)
        skewness = df[col].skew()
        
        # 2. Ako je asimetrija visoka (> 0.75), primenjujemo log(x + 1)
        # Log transformacija pomaže algoritmima da bolje uoče obrasce 
        if abs(skewness) > 0.75:
            df_scaled[col] = np.log1p(df[col])
            
    # 3. Standardizacija (Z-score scaling) - mentorov zahtev 
    scaler = StandardScaler()
    df_scaled[columns_to_process] = scaler.fit_transform(df_scaled[columns_to_process])
    
    return df_scaled