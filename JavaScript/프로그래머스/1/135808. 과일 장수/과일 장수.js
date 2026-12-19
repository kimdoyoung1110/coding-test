function solution(k, m, score) {
    let answer = 0;
    
    // sort해서 앞에서부터 m씩 자르기
    score.sort((a,b) => b-a);
    
    // answer
    for(let i=m-1; i<score.length; i+=m){
        answer += score[i] * m;
    }
    
    return answer;
}

/*
사과는 상태에 따라 1-K 점수
k 최상, 1 최하
한 상자에 M개 사과가 있고 상자에 담긴 사과 중 가장 낮은 점수가 p점 일때, 해당 상자의 가격은 p*m

가능한 많은 사과 팔았을때 최대 이익. 사과는 상자 단위로만 판매.

*/