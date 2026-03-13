#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的命令行计算器程序
支持加、减、乘、除四则运算
"""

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
        raise ValueError("除数不能为零！")
    return x / y

def get_number(prompt):
    """获取用户输入的数字"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("输入无效，请输入一个数字。")

def get_operation():
    """获取用户选择的运算符"""
    operations = {
        '1': ('+', add),
        '2': ('-', subtract),
        '3': ('*', multiply),
        '4': ('/', divide)
    }
    
    print("\n请选择运算：")
    print("1. 加法 (+)")
    print("2. 减法 (-)")
    print("3. 乘法 (*)")
    print("4. 除法 (/)")
    
    while True:
        choice = input("请输入选项 (1/2/3/4): ")
        if choice in operations:
            return operations[choice]
        else:
            print("无效的选项，请重新选择。")

def main():
    """主函数"""
    print("=" * 40)
    print("欢迎使用简易计算器".center(40))
    print("=" * 40)
    
    while True:
        # 获取运算符
        op_symbol, op_func = get_operation()
        
        # 获取两个数字
        num1 = get_number("\n请输入第一个数字：")
        num2 = get_number("请输入第二个数字：")
        
        # 计算结果
        try:
            result = op_func(num1, num2)
            print(f"\n结果：{num1} {op_symbol} {num2} = {result}")
        except ValueError as e:
            print(f"\n错误：{e}")
        
        # 询问是否继续
        continue_calc = input("\n是否继续计算？(y/n): ").lower()
        if continue_calc != 'y':
            print("\n感谢使用，再见！")
            break
        
        print("\n" + "-" * 40)

if __name__ == "__main__":
    main()
