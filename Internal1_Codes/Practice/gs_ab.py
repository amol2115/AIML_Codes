# import math
# MAX, MIN = 1000, -1000

# def minimax(curDepth, nodeIndex, maxTurn, values, alpha, beta):
#     if curDepth==int(math.log2(len(values))):
#         return values[nodeIndex]
    
#     if maxTurn:
#         best=MIN
#         for i in range(2):
#             val = minimax(curDepth+1, nodeIndex*2+i, False, values, alpha, beta)
#             best = max(best, val)
#             alpha = max(alpha, best)
#             if (beta<=alpha):
#                 break 
#         return best

#     else:
#         best=MAX
#         for i in range(2):
#             val = minimax(curDepth+1, nodeIndex*2+i, True, values, alpha, beta)
#             best = min(best, val)
#             beta = min(beta, best)
#             if (beta<=alpha):
#                 break
#         return best

import math

MAX, MIN = 1000, -1000

def minimax(depth, nodeIndex, maximizingPlayer, values, alpha, beta):
    # Now it dynamically checks the correct bottom of the tree
    if depth == int(math.log2(len(values))):
        return values[nodeIndex]

    if maximizingPlayer:
        best = MIN
        for i in range(2):
            val = minimax(depth + 1, nodeIndex * 2 + i, False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best

    else:
        best = MAX
        for i in range(2):
            val = minimax(depth + 1, nodeIndex * 2 + i, True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best

scores = [3,5,7,9,10,15,11,8]
print("Optimal Value: ", minimax(0, 0, True, scores, MIN, MAX)) 