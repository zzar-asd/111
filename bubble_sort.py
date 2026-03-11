def bubble_sort(arr):
    """
    冒泡排序算法
    
    参数:
        arr: 待排序的列表
    
    返回:
        排序后的列表
    """
    n = len(arr)
    
    # 外层循环控制趟数
    for i in range(n - 1):
        # 内层循环进行相邻元素比较和交换
        # 每趟排序后，最大的元素会"冒泡"到末尾
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                # 交换相邻元素
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr


# 优化版本：如果某趟排序中没有发生交换，说明已经有序，可以提前结束
def bubble_sort_optimized(arr):
    """
    优化版冒泡排序算法
    
    参数:
        arr: 待排序的列表
    
    返回:
        排序后的列表
    """
    n = len(arr)
    
    for i in range(n - 1):
        swapped = False  # 标记本趟是否发生交换
        
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # 如果没有发生交换，说明已经有序，提前结束
        if not swapped:
            break
    
    return arr


# 测试代码
if __name__ == "__main__":
    # 测试用例
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 1, 4, 2, 8],
        [3, 0, -1, 5, 2],
        [1],
        [],
        [9, 7, 5, 3, 1]
    ]
    
    print("=== 基础版冒泡排序 ===")
    for i, test in enumerate(test_cases):
        result = bubble_sort(test.copy())
        print(f"测试 {i+1}: {test} -> {result}")
    
    print("\n=== 优化版冒泡排序 ===")
    for i, test in enumerate(test_cases):
        result = bubble_sort_optimized(test.copy())
        print(f"测试 {i+1}: {test} -> {result}")
