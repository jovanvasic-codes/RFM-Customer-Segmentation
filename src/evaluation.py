import pandas as pd
import time
import itertools
from sklearn.metrics import silhouette_score, davies_bouldin_score

def run_full_evaluation(labels_df, scaled_df):
    """
    Automatski evaluira svih 128 modela na osnovu njihovih specifičnih RFM koordinata.
    """
    # 1. Definisanje varijacija (identično kao u Notebooku 03)
    r_variants = ['Recency_Standard', 'Recency_Prosek_3', 'Recency_Exp_Weighted', 'Recency_Active_Days_Pct']
    f_variants = ['Frequency_Standard', 'Frequency_Ritam', 'Frequency_Interval', 'Frequency_Kontinuitet']
    m_variants = ['Monetary_Standard', 'Monetary_AOV', 'Monetary_Weekly_Avg', 'Monetary_Weighted']
    all_combinations = list(itertools.product(r_variants, f_variants, m_variants))

    evaluation_results = []
    start_time = time.time()

    print(f"Započinjem evaluaciju {len(labels_df.columns)} modela...")

    for i, (r_col, f_col, m_col) in enumerate(all_combinations):
        model_id = f"M{i+1}"
        # Ključno: Uzimamo tačno one kolone koje je taj model koristio
        X = scaled_df[[r_col, f_col, m_col]]
        
        for algo in ['KMeans', 'Agglo']:
            col_name = f"{model_id}_{algo}"
            if col_name not in labels_df.columns:
                continue
                
            labels = labels_df[col_name]
            
            # Izračunavanje metrika
            sil = silhouette_score(X, labels)
            dbi = davies_bouldin_score(X, labels)
            
            # Analiza distribucije klastera
            counts = labels.value_counts()
            
            evaluation_results.append({
                'Model_ID': col_name,
                'Algorithm': algo,
                'R_Variant': r_col,
                'F_Variant': f_col,
                'M_Variant': m_col,
                'Silhouette': sil,
                'DBI': dbi,
                'Min_Cluster': counts.min(),
                'Max_Cluster': counts.max(),
                'Cluster_Std': counts.std()
            })
            
        if (i + 1) % 10 == 0:
            print(f"Obrađeno: {i+1}/64 RFM kombinacija...")

    total_time = (time.time() - start_time) / 60
    print(f"\nEvaluacija završena za {total_time:.2f} minuta.")
    
    return pd.DataFrame(evaluation_results)