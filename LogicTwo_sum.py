def two_sum_fast(numbers, target):
    seen = {}  # เก็บ {ตัวเลข: ตำแหน่ง}
    for i, num in enumerate(numbers):
        needed = target - num
        if needed in seen:
            return [seen[needed], i]
        seen[num] = i
        
print(two_sum_fast([2, 7, 11, 15], 9))  # Output: [0, 1]