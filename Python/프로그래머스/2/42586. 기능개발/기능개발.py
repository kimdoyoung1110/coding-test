import math

def solution(progresses, speeds):
    result = []
    day_stack = []
    
    for i in range(len(progresses)):
        day_stack.append(math.ceil((100 - progresses[i]) / speeds[i]))
        
    current = day_stack[0]
    count = 1
        
    for i in range(1, len(day_stack)):
        if current >= day_stack[i]:
            count += 1
        else:
            result.append(count)
            current = day_stack[i]
            count = 1

    result.append(count)    
    return result
            