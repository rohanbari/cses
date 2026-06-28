def solution(arr: list[int]) -> int:
    minMoves = 0
    
    elem = arr[0]
    for i in range(1, len(arr)):
        if elem > arr[i]:
            minMoves += elem - arr[i]
        else:
            elem = arr[i]

    return minMoves

N = input()
inLine = input()
arr = [int(x) for x in inLine.split()]

print(solution(arr))
