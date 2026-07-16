from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score


def build_personas(feature_df):

    # Keep month separately
    months = feature_df["Month"]

    # Features for ML
    X = feature_df.drop(columns=["Month"])

    # Standardize
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    best_score = -1
    best_model = None
    best_k = 2

    # Find best K
    for k in range(2, 7):

        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        labels = model.fit_predict(X_scaled)

        score = silhouette_score(X_scaled, labels)

        print(f"K={k}  Silhouette={score:.3f}")

        if score > best_score:
            best_score = score
            best_model = model
            best_k = k

    feature_df["Cluster"] = best_model.predict(X_scaled)

    print(f"\nBest K = {best_k}")

    return feature_df, best_model