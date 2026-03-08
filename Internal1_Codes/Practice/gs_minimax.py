import math

def minimax(curDepth, nodeIndex, maxTurn, scores, targDepth):
    if curDepth==targDepth:
        return scores[nodeIndex]
    
    if maxTurn:
        return max(
            minimax(curDepth+1, nodeIndex*2, False, scores, targDepth),
            minimax(curDepth+1, nodeIndex*2+1, False, scores, targDepth)
        )
    
    else:
        return min(
            minimax(curDepth+1, nodeIndex*2, True, scores, targDepth),
            minimax(curDepth+1, nodeIndex*2+1, True, scores, targDepth)
        )

scores = [3,5,7,9,10,15,11,8]
targDepth = int(math.log2(len(scores)))
print("Optimal Value: ", minimax(0, 0, True, scores, targDepth))