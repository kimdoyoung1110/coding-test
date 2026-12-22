function solution(n) {
    let result = []
    let i = 2;
    // 2부터 제곱근까지 N을 나누고 만약 나눠지면 소수가 아님.
    while(i!= n){
        if(isPrime(i)){
            result.push(i)
        }
        i++
    }
    if(isPrime(n)) result.push(n)
    return result.length
    
}

function isPrime(k){
    let p = Math.sqrt(k);
    
    for(let i=2; i<=Math.trunc(p);i++){
        if(k%i===0) {
            return false
        }
    }
    return true
}