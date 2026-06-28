def solution(nums: list[int]) -> int:
    n = len(nums) + 1
    fullSum = n * (n+1) // 2
    actualSum = sum(nums)

    return fullSum - actualSum

N = int(input())

nums = input()
elements = [int(x) for x in nums.split()]
print(solution(elements))
