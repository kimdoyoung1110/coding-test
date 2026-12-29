import math

def isPrime(num):
    if num < 2:
        return False
    else:
        for i in range(2, int(math.sqrt(num))+1):
            if num % i == 0:
                return False
        return True

def solution(numbers):
    num_set = set()
    visited = [False] * len(numbers)
    
    def dfs(current_str):
        if current_str != "":
            num_set.add(int(current_str))
            
        for i in range(len(numbers)):
            if not visited[i]:
                visited[i] = True
                dfs(current_str + numbers[i])
                visited[i] = False
    dfs("")
    
    count = 0
    for num in num_set:
        if isPrime(num):
            count+=1
    return count
    
    
    