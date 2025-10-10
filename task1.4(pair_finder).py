class PairFinder:
    def __init__(self, numbers):
        self.numbers = numbers
    def find_pair(self, target):
        for i in range(len(self.numbers)):
            for j in range(i + 1, len(self.numbers)):
                if self.numbers[i] + self.numbers[j] == target:
                    return i, j
        return None
numbers = [10, 20, 10, 40, 50, 60, 70]
target = 50
finder = PairFinder(numbers)
result = finder.find_pair(target)

print("Output:", result) 
