def solution(seq: str) -> int:
    maxReps = 0
    curReps = 0
    curr = seq[0]
    
    for dna in seq:
        if dna == curr:
            curReps += 1
            continue

        maxReps = max(maxReps, curReps)
        curReps = 1
        curr = dna
        
    return max(maxReps, curReps)

sequence = input()
print(solution(sequence))
