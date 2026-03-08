def backtrack(assignment, variables, domains, constraints):
    if len(assignment)==len(variables):
        return assignment
    
    var = [v for v in variables if v not in assignment][0]

    for value in domains[var]:
        valid = True
        for constraint in constraints:
            if not constraint(assignment, var, value):
                valid = False
                break 
        if valid:
            assignment[var]=value 
            res = backtrack(assignment, variables, domains, constraints)

            if res:
                return res
            
            del assignment[var]
    
    return None 

def example_constraint(assignment, variable, value):
    for var, val in assignment.items():
        if val==value:
            return False
    return True

variables = ['X1', 'X2', 'X3']

domains = {'X1' : [1,2,3], 'X2' : [1,2,3], 'X3' : [1,2,3]}
constraints = [example_constraint]

assignment={}

sol = backtrack(assignment, variables, domains, constraints)

if sol:
    print("Solution: ", sol)
else:
    print("No solution")