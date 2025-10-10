class ThreeSumFinder:
    def __init__(self, numbers):
        self.numbers = sorted(numbers)
    def find_triplets(self):
        result = []
        n = len(self.numbers)
        for i in range(n - 2):
            if i > 0 and self.numbers[i] == self.numbers[i - 1]:
                continue 
            left, right = i + 1, n - 1
            while left < right:
                total = self.numbers[i] + self.numbers[left] + self.numbers[right]
                if total == 0:
                    result.append([self.numbers[i], self.numbers[left], self.numbers[right]])
                    left += 1
                    right -= 1
                    while left < right and self.numbers[left] == self.numbers[left - 1]:
                        left += 1
                    while left < right and self.numbers[right] == self.numbers[right + 1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return result
numbers = [-25, -10, -7, -3, 2, 4, 8, 10]
finder = ThreeSumFinder(numbers)
print("Output:", finder.find_triplets())
