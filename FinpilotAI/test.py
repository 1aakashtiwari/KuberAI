from preprocessing import load_data
from feature_engineering import build_monthly_feature_matrix
from persona import build_personas
from persona_labels import assign_persona_labels, get_dominant_persona

# Load data
df = load_data("data/Personal_Finance_Dataset.csv")

# Feature engineering
monthly = build_monthly_feature_matrix(df)

# K-Means
persona_df, model = build_personas(monthly)

# Add labels
persona_df = assign_persona_labels(persona_df)

# Overall persona
dominant_persona = get_dominant_persona(persona_df)

print(persona_df[["Month", "Cluster", "Persona"]])

print("\nOverall Financial Persona:")

print(dominant_persona)