import heapq

# --- KEEP ALL YOUR HELPER FUNCTIONS EXACTLY AS THEY WERE ---
goal = [[1,2,3], [4,5,6], [7,8,0]]
moves = [(0,1),(1,0),(0,-1),(-1,0)]

def heuristic(state):
    count = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1
    return count

def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i,j

def neighbours(state):
    x,y = find_zero(state)
    result = []
    for dx,dy in moves:
        nx,ny = x+dx,y+dy
        if 0<=nx<3 and 0<=ny<3:
            new_state = [row[:] for row in state]
            new_state[x][y],new_state[nx][ny] = new_state[nx][ny],new_state[x][y]
            result.append(new_state)
    return result

# --- THE UPDATED A* ENGINE ---

def a_star(start):
    pq = []
    count = 0  # Tie-breaker to prevent Python from comparing lists
    
    # Push format: (f_score, count, current_g, state)
    # Start has 0 steps taken (g=0)
    heapq.heappush(pq, (heuristic(start), count, 0, start))
    
    parent = {str(start): None}
    
    # Track the shortest known path (g) to each state
    g_scores = {str(start): 0} 

    while pq:
        # Pop the state with the lowest f_score
        f_score, _, current_g, state = heapq.heappop(pq)

        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[str(state)]
            return path[::-1]

        for next_state in neighbours(state):
            new_g = current_g + 1
            state_str = str(next_state)

            # If this is a completely new board, OR we found a faster way to reach it
            if state_str not in g_scores or new_g < g_scores[state_str]:
                g_scores[state_str] = new_g
                f = new_g + heuristic(next_state) # The A* Formula!
                
                count += 1
                heapq.heappush(pq, (f, count, new_g, next_state))
                parent[state_str] = state

    return None


# --- TESTING ---
start = [[1,2,3],
         [0,4,6],
         [7,5,8]]

solution = a_star(start)

print("Steps to reach goal:\n")
step = 0
for state in solution:
    print("Step", step)
    for row in state:
        print(row)
    print()
    step += 1