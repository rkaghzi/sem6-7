import pandas as pd
from collections import Counter
from itertools import combinations

# --- Step 1: Load Dataset ---
df = pd.read_csv("filtered_sample_1.2M.csv")

# --- Step 2: Normalize Column Names ---
df.rename(columns={
    "user_id": "User_Id",
    "checkin_date": "Date_Tracked",
    "trackable_name": "Trackable_Name",
    "trackable_value": "Trackable_Value"
}, inplace=True)

# --- Step 3: Filter Out Non-Symptom Entries ---
# Exclude known non-symptoms (like steps, calories, etc.)
non_symptoms = ["Steps", "Calories", "Water", "Walking", "Running", "Weight", "Hours Slept"]
df = df[~df["Trackable_Name"].isin(non_symptoms)]

# Optional: limit to top N frequent symptoms
top_symptoms = df["Trackable_Name"].value_counts().nlargest(100).index
df = df[df["Trackable_Name"].isin(top_symptoms)]

# --- Step 4: Pivot to User-Date Symptom Matrix ---
pivot_df = df.pivot_table(
    index=["User_Id", "Date_Tracked"], 
    columns="Trackable_Name", 
    values="Trackable_Value", 
    aggfunc="max"
)

pivot_df.reset_index(inplace=True)

# --- Step 5: Extract Co-Occurrence Rules ---
threshold = 5  # Treat values > 5 as “significant presence of symptom”
frequent_pairs = Counter()
symptom_columns = pivot_df.columns.difference(["User_Id", "Date_Tracked"])

for _, row in pivot_df.iterrows():
    # Get all symptoms with strong presence
    high_symptoms = [
        s for s in symptom_columns 
        if pd.notna(row[s]) and isinstance(row[s], (int, float)) and row[s] > threshold
    ]
    for pair in combinations(sorted(high_symptoms), 2):
        frequent_pairs[pair] += 1

# --- Step 6: Select Top Co-Occurring Symptom Pairs ---
top_pairs = frequent_pairs.most_common(15)

# --- Step 7: Write Rules to generated_rules.py ---
with open("generated_rules.py", "w", encoding="utf-8") as f:
    f.write("from diagnostic_agent import Rule\n\n")
    f.write("def get_generated_rules():\n")
    f.write("    return [\n")
    for (s1, s2), _ in top_pairs:
        f.write(f"        Rule({{{repr(s1)}: {threshold + 1}, {repr(s2)}: {threshold + 1}}}, \"Check for related condition\"),\n")
    f.write("    ]\n")

print("✅ Rule generation complete. Top 15 rules saved in generated_rules.py.")
print("Generated rules based on co-occurrence of symptoms have been saved to 'generated_rules.py'.")
print("You can now import these rules into your diagnostic agent for further analysis.")