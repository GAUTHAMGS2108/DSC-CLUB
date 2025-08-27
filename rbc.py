import pandas as pd

# Step 1: Load dataset from CSV
df = pd.read_csv("movies.csv")

# Step 2: Define rules for classification
def classify(row):
    # Rule 1: High rating and big budget
    if row["Rating"] >= 7 and row["Budget"] >= 50:
        return "Hit"
    # Rule 2: Action movies with long duration and strong rating
    elif row["Genre"] == "Action" and row["Duration"] > 130 and row["Rating"] > 7.5:
        return "Hit"
    # Otherwise Flop
    else:
        return "Flop"

# Step 3: Apply rules
df["Prediction"] = df.apply(classify, axis=1)

# Step 4: Save results back to CSV (optional)
df.to_csv("movies_with_predictions.csv", index=False)

# Step 5: Print results
print(df)
