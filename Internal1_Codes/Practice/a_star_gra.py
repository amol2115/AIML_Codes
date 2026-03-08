def a_star(graph, start, goal, h):
    open_states = {start}
    closed_states = set()
    g = {start:0}
    parent= {start:None}
    
    while open_states:
        n = min(open_states, key=lambda x : g[x]+h[x])

        if goal==n:
            path=[]
            while (parent[n]!=None):
                path.append(n)
                n=parent[n] 
            path.append(start)
            path.reverse()
            return path
        
        for (m, cost) in graph[n]:
            if m not in open_states and m not in closed_states:
                open_states.add(m)
                parent[m]=n
                g[m]=g[n]+cost
            else:
                if g[m]>g[n]+cost:
                    g[m]=g[n]+cost
                    parent[m]=n
                    if m in closed_states:
                        open_states.add(m)
                        closed_states.remove(n)
        
        open_states.remove(n)
        closed_states.add(n)


graph = {'A':[('B', 1), ('C', 3)], 'B':[('D', 2), ('E', 1)], 'C': [('F', 5)], 'D':[], 'E':[('F', 2)], 'F':[]}
h = {'A':5, 'B':4, 'C':3, 'D':2, 'E':1, 'F':0}
print("Path: ", a_star(graph, 'A', 'F', h))