class Solution:
    def binary_search(self, nums, target):
        if target not in nums:
            return f'O número {target} não está na lista.'
        tries = 0
        lowest = 0
        highest = len(nums) - 1

        while lowest <= highest:
            tries += 1
            mid = (lowest + highest) // 2
            guess = nums[mid]

            if target == guess:
                return f'Binary Search has found the number {target}, in a list between {nums[0]} and {nums[-1]}, in {tries} tries.'
            elif target > guess:
                lowest = mid + 1
            else:
                highest = mid - 1

solution = Solution()
lista = [1, 3, 4, 6, 7, 8, 9, 11, 13, 14, 16, 17, 20]
print(solution.binary_search(lista, 12))
print(solution.binary_search(list(range(1, 257)), 1))
print(solution.binary_search(list(range(1, 101)), 48))
print(solution.binary_search(list(range(5, 1242)), 6))
print(solution.binary_search(list(range(1, 240001)), 240000))
