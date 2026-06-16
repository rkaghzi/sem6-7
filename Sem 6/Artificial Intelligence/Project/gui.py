import tkinter as tk
from tkinter import messagebox

# Import your real agent here
from diagnostic_agent import DiagnosticAgent
from generated_rules import get_generated_rules

class DiagnosisApp:
    def __init__(self, root, agent, symptom_list):
        self.agent = agent
        self.entries = {}

        tk.Label(root, text="Symptom Checker", font=("Helvetica", 18)).pack(pady=10)

        form = tk.Frame(root)
        form.pack(padx=10, pady=5)

        for s in symptom_list:
            row = tk.Frame(form)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=s, width=20, anchor="w").pack(side="left")
            ent = tk.Entry(row)
            ent.pack(side="right", fill="x", expand=True)
            self.entries[s] = ent

        tk.Button(root, text="Diagnose", command=self.diagnose).pack(pady=10)

    def diagnose(self):
        inputs = {}
        for sym, ent in self.entries.items():
            val = ent.get()
            if val:
                try:
                    inputs[sym] = int(val)
                except ValueError:
                    messagebox.showwarning("Invalid Input", f"Please enter a number for '{sym}'")
                    return

        result = self.agent.diagnose(inputs)
        if not result:
            result = ["No matching diagnosis found."]
        messagebox.showinfo("Diagnosis", "\n".join(result))


# Only run GUI if this file is executed directly
if __name__ == "__main__":
    # Create your real agent
    agent = DiagnosticAgent(get_generated_rules())

    #agent = DiagnosticAgent() changed to above one.

    # Define a sample list of symptoms expected in the form
    symptom_list = ["Fever", "Cough", "Fatigue", "Headache", "Nausea"
        # You can dynamically load this from your dataset/rules later     
    ]

    root = tk.Tk()
    root.title("Chronic Diseases Diagnostic Tool")
    app = DiagnosisApp(root, agent, symptom_list)
    root.mainloop()
