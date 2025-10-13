def find_min_max(arr):
    if len(arr) == 1:
        return arr[0], arr[0]
    if len(arr) == 2:
        return (arr[0], arr[1]) if arr[0] < arr[1] else (arr[1], arr[0])
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    main_min = left_min if left_min < right_min else right_min
    main_max = left_max if left_max > right_max else right_max    
    return main_min, main_max
 
if __name__ == "__main__":
    result = find_min_max([13, 7, 10, 9, 12, 8, 4, 6, 100, 32, 0, 5, 23, 17, 56])
    print("|--------------------------|")
    print("| Мінімум:", result[0])    
    print("|--------------------------|")
    print("| Максимум:", result[1])
    print("|--------------------------|")
