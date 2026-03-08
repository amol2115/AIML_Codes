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

graph = {'A' : ['B', 'C'], 
         'B' : ['A', 'C', 'D'],
         'C' : ['A', 'B', 'D'],
         'D' : ['B', 'C']}

def map_coloring_constraint(assignment, variable, value):
    for neighbour in graph[variable]:
        if neighbour in assignment and assignment[neighbour]==value:
            return False
    return True

if __name__=="__main__":
    variables = ['A', 'B', 'C', 'D']
    colors = ['Red', 'Green', 'Blue']
    domains = {'A':colors, 'B':colors, 'C': colors, 'D':colors}
    assignment = {}
    constraints = [map_coloring_constraint]
    sol = backtrack(assignment, variables, domains, constraints)
    if sol:
        print("Solution: ", sol)
    else:
        print("No solution")