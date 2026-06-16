# diagnostic_agent.py
from Rule import Rule
from generated_rules import get_generated_rules

class DiagnosticAgent:
    def __init__(self, rules):
        """
        rules: list of Rule objects
        """
        self.rules = rules

    def diagnose(self, patient_input):
        """
        patient_input: dict of observed symptoms/conditions
        Returns: list of matched diagnostic outcomes
        """
        diagnoses = []
        for rule in self.rules:
            result = rule.evaluate(patient_input)
            if result:
                diagnoses.append(result)
        return diagnoses
