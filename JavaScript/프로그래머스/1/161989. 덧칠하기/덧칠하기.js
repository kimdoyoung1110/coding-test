function solution(n, m, section) {
    let count = 0;
    let painted = 0; // 현재 룰러로 칠해진 마지막 번호
    for(const pos of section){
        if(pos>painted){
            count++;
            painted = pos + m - 1;
        }
    }
    return count;
}
/*
1미터를 n개로 나눠서 왼쪽부터 1번~n번 번호 붙임.
벽에 페인트 칠하는 룰러의 길이는 m미터
n을 벗어나면 안됨. 구역의 일부분만 포함되도록 칠하면 안됨.
페인트 수 최소화
*/