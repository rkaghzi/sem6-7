class Rule:
    def __init__(self, conditions, outcome):
        """
        conditions: dict of symptom name -> minimum value (e.g., {"Fatigue": 7})
        outcome: diagnostic suggestion (string)
        """
        self.conditions = conditions
        self.outcome = outcome

    def evaluate(self, inputs):
        """
        inputs: dict of symptom name -> reported value (0-10)
        Returns the outcome if rule matches, else None.
        """
        for symptom, min_val in self.conditions.items():
            if inputs.get(symptom, 0) < min_val:
                return None
        return self.outcome
