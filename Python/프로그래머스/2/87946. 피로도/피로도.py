def solution(k, dungeons):
    visited = [False] * len(dungeons) # 방문 리스트
    
    def dfs(k, count):
        max_count = count # 던전 탐험 횟수 최대값
        
        for i in range(len(dungeons)):
            if not visited[i] and dungeons[i][0] <= k:
                visited[i] = True
                max_count = max(max_count, dfs(k-dungeons[i][1], count + 1)) # 현재 피로도, 횟수 더해서 다음으로 넘김 -> 현재 max 값과 dfs 돈 max 값 중 최댓값을 갱신
                visited[i] = False
        
        return max_count # max 값 리턴
    
    return dfs(k, 0)
    