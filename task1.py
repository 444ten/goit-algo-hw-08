import heapq

def min_connection_cost(cables):
    if len(cables) <= 1:
        return 0
    
    heapq.heapify(cables)
    
    total_cost = 0
    
    while len(cables) > 1:
        cable1 = heapq.heappop(cables)
        cable2 = heapq.heappop(cables)
        
        current_connection_cost = cable1 + cable2
        
        total_cost += current_connection_cost
        
        heapq.heappush(cables, current_connection_cost)
        
    return total_cost


if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print(f"Cables: {cables}")
    print(f"Min cost: {min_connection_cost(list(cables))}") # 29
    