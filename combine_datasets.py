import pandas as pd

# Load both datasets
business = pd.read_csv("business.csv")
economy = pd.read_csv("economy.csv")

# Add a new column to identify fare type (optional but very useful)
business["class"] = "Business"
economy["class"] = "Economy"

# Combine both datasets
combined = pd.concat([business, economy], ignore_index=True)

# Save the final combined dataset
combined.to_csv("combined_dataset.csv", index=False)

print("Datasets combined successfully! File saved as combined_dataset.csv")
