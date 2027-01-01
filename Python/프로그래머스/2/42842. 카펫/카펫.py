def solution(brown, yellow):
    total = brown + yellow
    
    # 세로 길이 3이상 / 가로가 더 길기때문에 total 루트 씌워서까지만 확인
    for h in range(3, int(total**0.5)+1):
        # total이랑 나눠지면 해당 i에서 세로 길이 확정
        if total % h == 0:
            # 가로 길이
            w = int(total / h)
            
            # 각 단계의 w, h에서 2를 각각 빼서 yellow 개수랑 같은지 비교
            if (w-2)*(h-2) == yellow:
                return [w,h]
    
