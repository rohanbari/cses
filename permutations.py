def solution(n: int) -> list[int]:
    odd = [x for x in range(1, n + 1) if x % 2 == 1]
    even = [x for x in range(1, n + 1) if x % 2 == 0]
    
    return even + odd

N = int(input())
if N == 2 or N == 3:
    print("NO SOLUTION")
else:    
    perm = solution(N)
    print(*perm)
