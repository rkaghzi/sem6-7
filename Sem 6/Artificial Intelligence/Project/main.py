# main.py

from search_optimization import hill_climb_optimize, a_star_search
import pandas as pd
from tkinter import Tk
from gui import DiagnosisApp
from diagnostic_agent import DiagnosticAgent
from generated_rules import get_generated_rules

df = pd.read_csv('filtered_sample_1.2M.csv')
rules = get_generated_rules()
agent = DiagnosticAgent(rules)

# Sample patient input
sample_input = {
    "Fatigue": 8,
    "Joint Pain": 7,
    "Depression": 6,
    "Insomnia": 5,
    "Weight Gain": 4
}

print("Rule-Based Diagnosis:", agent.diagnose(sample_input))

# Hill Climbing Optimization
symptom = 'Fatigue'
best_thresh, score = hill_climb_optimize(rules, df.head(1000), symptom)
print(f"Hill Climbing Best Threshold for {symptom}: {best_thresh} with score: {score}")

# Genetic Rule Creation
#symptoms = list(df.columns)
#genetic_rule = genetic_optimize(df.head(1000), symptoms)
#print("Genetically Evolved Rule:", genetic_rule.conditions, "->", genetic_rule.outcome)

# A* Diagnosis Path
path = a_star_search(rules, sample_input)
if path:
    print("A* Diagnosis Path:")
    for step in path:
        print("  ", step.conditions, "->", step.outcome)
else:
    print("A* found no match")


if __name__ == "__main__":
    root = Tk()
    root.title("Chronic Diseases Diagnosis System")
    rules = get_generated_rules()
    agent = DiagnosticAgent(rules)
    symptoms = set()
    for r in rules:
        symptoms.update(r.conditions.keys())
    app = DiagnosisApp(root, agent, sorted(symptoms))
    root.mainloop()
