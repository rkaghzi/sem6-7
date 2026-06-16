import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns

# Load pivoted data
df = pd.read_csv("pivoted_data.csv")  # Must contain "Diagnosis" column

# Drop non-feature columns
X = df.drop(columns=["User_Id", "Date_Tracked", "Diagnosis"], errors="ignore")
y = df["Diagnosis"]

# Fill missing symptom values with 0
X.fillna(0, inplace=True)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Decision Tree
clf = DecisionTreeClassifier(max_depth=5)
clf.fit(X_train, y_train)

# Evaluate accuracy
y_pred = clf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Decision Tree Accuracy: {accuracy:.2f}")

# Export human-readable rules
tree_text = export_text(clf, feature_names=list(X.columns))
print("🧠 Extracted Rules from Decision Tree:\n")
print(tree_text)

# Plot feature importances
feature_importances = pd.Series(clf.feature_importances_, index=X.columns)
top_features = feature_importances.sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_features, y=top_features.index, palette="viridis")
plt.title("Top 10 Symptom Importances in Diagnosis")
plt.xlabel("Importance")
plt.ylabel("Symptom")
plt.tight_layout()
plt.savefig("feature_importance.png")
plt.show()

# OPTIONAL: Tree Diagram (Good for report/demo)
plt.figure(figsize=(20, 10))
plot_tree(clf, feature_names=X.columns, class_names=clf.classes_, filled=True, rounded=True)
plt.title("Decision Tree Visualization")
plt.savefig("decision_tree.png")
plt.show()
