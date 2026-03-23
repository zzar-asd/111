#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的加减乘除计算器
"""

def add(a, b):
    """加法"""
    return a + b

def subtract(a, b):
    """减法"""
    return a - b

def multiply(a, b):
    """乘法"""
    return a * b

def divide(a, b):
    """除法"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

def calculate(a, operator, b):
    """
    根据运算符执行相应的计算
    
    参数:
        a: 第一个操作数
        operator: 运算符 (+, -, *, /)
        b: 第二个操作数
    
    返回:
        计算结果
    """
    operators = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }
    
    if operator not in operators:
        raise ValueError(f"不支持的运算符: {operator}")
    
    return operators[operator](a, b)

if __name__ == "__main__":
    # 示例用法
    print("简单计算器示例:")
    print(f"10 + 5 = {calculate(10, '+', 5)}")
    print(f"10 - 5 = {calculate(10, '-', 5)}")
    print(f"10 * 5 = {calculate(10, '*', 5)}")
    print(f"10 / 5 = {calculate(10, '/', 5)}")
    
    # 交互式计算器
    print("\n--- 交互式计算器 ---")
    try:
        num1 = float(input("请输入第一个数字: "))
        op = input("请输入运算符 (+, -, *, /): ")
        num2 = float(input("请输入第二个数字: "))
        
        result = calculate(num1, op, num2)
        print(f"结果: {num1} {op} {num2} = {result}")
    except ValueError as e:
        print(f"错误: {e}")
    except Exception as e:
        print(f"发生错误: {e}")
