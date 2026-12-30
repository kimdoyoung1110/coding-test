from collections import defaultdict

def solution(clothes):
    group = defaultdict(list)
    
    for name, category in clothes:
        group[category].append(name)
        
    result = 1
    
    for items in group.values():
        result *= (len(items)+1)
        
    return result-1;
    