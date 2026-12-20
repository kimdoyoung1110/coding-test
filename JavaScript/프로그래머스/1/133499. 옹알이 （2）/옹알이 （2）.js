function solution(babbling) {
    const niece = ["aya","ye","woo","ma"];
    let result = 0;
    
    for(let i=0;i<babbling.length;i++){
        let tmp = "";
        let prev = ""; // 연속된 발음 횟수 X
        let arr = babbling[i].split("");
        
        for(let j=0;j<arr.length;j++){
            tmp += arr[j]
            
            if (niece.includes(tmp) && prev !== tmp){
                prev = tmp;
                tmp = "";
            }
        }
        if(tmp === ""){
            result += 1;
        }
    }
    
    
    return result;
}