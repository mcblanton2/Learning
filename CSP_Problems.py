from simpleai.search import CspProblem, backtrack
from simpleai.search.csp import MOST_CONSTRAINED_VARIABLE, LEAST_CONSTRAINING_VALUE


# Variables
variables = ('A', 'B', 'C')

# Domains
domains = {
    'A': [1, 2, 3],
    'B': [1, 3],
    'C': [1, 2],
}


# Constraint 1: A, B, and C must all be different
def const_different(variables, values):
    return len(values) == len(set(values))


# Constraint 2: A must be greater than C
def const_one_bigger_other(variables, values):
    return values[0] > values[1]


# Constraint 3: A and C must be one odd and one even
def const_one_odd_one_even(variables, values):
    return values[0] % 2 != values[1] % 2


# Constraints
constraints = [
    (('A', 'B', 'C'), const_different),
    (('A', 'C'), const_one_bigger_other),
    (('A', 'C'), const_one_odd_one_even),
]


# Create CSP problem
problem = CspProblem(variables, domains, constraints)


print("Backtracking WITHOUT heuristics:")
result1 = backtrack(problem)
print(result1)


print("\nBacktracking WITH heuristics:")
result2 = backtrack(
    problem,
    variable_heuristic=MOST_CONSTRAINED_VARIABLE,
    value_heuristic=LEAST_CONSTRAINING_VALUE
)
print(result2)