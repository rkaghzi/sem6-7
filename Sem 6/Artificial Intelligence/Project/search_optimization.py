# search_optimization.py

import random
import heapq
from diagnostic_agent import Rule

# ---------- HILL CLIMBING ----------

def hill_climb_optimize(rules, data, symptom):
    """Tune threshold for a specific symptom in all rules to increase match count."""
    best_score = 0
    best_threshold = 0
    for threshold in range(1, 11):
        modified_rules = [
            Rule({**r.conditions, symptom: threshold}, r.outcome) if symptom in r.conditions else r
            for r in rules
        ]
        matches = sum(
            any(rule.evaluate(row.dropna().to_dict()) for rule in modified_rules)
            for _, row in data.iterrows()
        )
        if matches > best_score:
            best_score = matches
            best_threshold = threshold
    return best_threshold, best_score


# ---------- GENETIC ALGORITHM ----------

#def generate_random_rule(symptoms):
 #   conditions = {symptom: random.randint(1, 10) for symptom in random.sample(symptoms, k=2)}
  #  outcome = "Genetic Diagnosis"
   # return Rule(conditions, outcome)

#def fitness(rule, data):
 #   return sum(rule.evaluate(row.dropna().to_dict()) is not None for _, row in data.iterrows())

#def genetic_optimize(data, symptoms, population_size=10, generations=5):
 #   population = [generate_random_rule(symptoms) for _ in range(population_size)]
    
  #  for _ in range(generations):
  #      scores = [(fitness(rule, data), rule) for rule in population] 
   #     scores.sort(reverse=True)
    #    parents = [rule for _, rule in scores[:population_size//2]]
        
        # Crossover + mutation
     #   children = []
      #  for i in range(len(parents)//2):
      #      c1 = generate_random_rule(symptoms)
       #     c2 = generate_random_rule(symptoms)
       #     children.extend([c1, c2])
        
       # population = parents + children

   #  return max(population, key=lambda r: fitness(r, data))


# ---------- A* SEARCH ----------

class Node:
    def __init__(self, state, path, cost, heuristic):
        self.state = state  # dict of symptoms observed
        self.path = path    # path of matched rules
        self.cost = cost    # cost to reach here
        self.heuristic = heuristic

    def __lt__(self, other):
        return (self.cost + self.heuristic) < (other.cost + other.heuristic)

def heuristic_fn(rule, input_symptoms):
    """Heuristic: number of matched conditions"""
    return -sum(symptom in input_symptoms and input_symptoms[symptom] >= val
                for symptom, val in rule.conditions.items())

def a_star_search(rules, input_symptoms):
    start = Node(state=input_symptoms, path=[], cost=0, heuristic=0)
    frontier = [start]

    while frontier:
        current = heapq.heappop(frontier)

        for rule in rules:
            if rule.evaluate(current.state):
                new_node = Node(current.state, current.path + [rule], current.cost + 1, heuristic_fn(rule, current.state))
                heapq.heappush(frontier, new_node)
                if len(new_node.path) >= 1:
                    return new_node.path

    return []
