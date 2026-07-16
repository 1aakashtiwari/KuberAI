def analyze_clusters(df):

    print(
        df.groupby("Cluster").mean(numeric_only=True)
    )