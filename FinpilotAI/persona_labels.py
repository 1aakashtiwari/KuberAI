import pandas as pd

# Mapping from cluster ID to readable persona
PERSONA_MAP = {
    0: "🔴 Financially Stressed",
    1: "🟢 Wealth Builder",
    2: "🟠 Lifestyle Spender"
}


def assign_persona_labels(persona_df):
    """
    Add readable persona names based on cluster IDs.
    """
    persona_df = persona_df.copy()
    persona_df["Persona"] = persona_df["Cluster"].map(PERSONA_MAP)

    return persona_df


def get_dominant_persona(persona_df):
    """
    Returns the persona that appears most often.
    """
    dominant = (
        persona_df["Persona"]
        .value_counts()
        .idxmax()
    )

    return dominant