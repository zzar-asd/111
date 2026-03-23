# 简单的加减乘除计算器

def add(x, y):
    """加法"""
    return x + y

def subtract(x, y):
    """减法"""
    return x - y

def multiply(x, y):
    """乘法"""
    return x * y

def divide(x, y):
    """除法"""
    if y == 0:
        return "错误：除数不能为零"
    return x / y

# 示例使用
if __name__ == "__main__":
    print("简单计算器")
    print("选择运算：")
    print("1. 加法")
    print("2. 减法")
    print("3. 乘法")
    print("4. 除法")
    
    # 示例计算
    num1 = 10
    num2 = 5
    
    print(f"\n示例：{num1} 和 {num2}")
    print(f"加法: {num1} + {num2} = {add(num1, num2)}")
    print(f"减法: {num1} - {num2} = {subtract(num1, num2)}")
    print(f"乘法: {num1} * {num2} = {multiply(num1, num2)}")
    print(f"除法: {num1} / {num2} = {divide(num1, num2)}")
