from collections import *

def solution(priorities, location):
    queue = deque(enumerate(priorities))
    result = 0
    
    while queue:
        index, value = queue.popleft()
        
        # 현재 index 부터 끝까지 큐에 우선순위 큰게 있는지?
        has_higher = False
        for i, v in queue:
            if value < v:
                has_higher = True
                break; # 하나 찾으면 바로 브레이크
            
        # 만약 has_higher이 true 라면 큐 뒤에 붙임. 아니면
        if has_higher == True:
            queue.append((index, value))
        else:
            result += 1
            if location == index:
                return result