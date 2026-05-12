def binary_search(arr, target):
    """
    Perform binary search on a sorted array.
    
    Args:
        arr (list): Sorted list of elements
        target: Element to search for
    
    Returns:
        int: Index of target if found, -1 otherwise
    """
    left, right = 0, len(arr) - 1
    comparisons = 0
    
    while left <= right:
        mid = left + (right - left) // 2  # Alternative mid calculation
        mid_val = arr[mid]
        comparisons += 1
        
        if mid_val == target:
            print(f"Found in {comparisons} comparisons")
            return mid
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1
    
    print(f"Not found after {comparisons} comparisons")
    return -1

def main():
    # Example usage with different test data
    sorted_array = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
    target = 8
    
    result = binary_search(sorted_array, target)
    
    if result != -1:
        print(f"Target {target} found at index {result}")
    else:
        print(f"Target {target} not found in the array")

if __name__ == "__main__":
    main()
