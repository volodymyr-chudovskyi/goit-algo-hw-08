import heapq

def min_connection_cost(cables):
    if len(cables) <= 1:
        return 0
    
    heapq.heapify(cables)
    
    total_cost = 0
    
    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        current_connection_cost = first + second
        total_cost += current_connection_cost
        
        heapq.heappush(cables, current_connection_cost)
        
    return total_cost

# Тест
cables = [4, 3, 2, 6]
print("Мінімальні витрати:", min_connection_cost(cables))