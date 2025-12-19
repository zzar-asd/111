#!/usr/bin/env python3
"""
绘制各种类型的三角形
"""

def draw_right_triangle(height):
    """绘制直角三角形"""
    print("直角三角形:")
    for i in range(1, height + 1):
        print('*' * i)
    print()

def draw_isosceles_triangle(height):
    """绘制等腰三角形"""
    print("等腰三角形:")
    for i in range(1, height + 1):
        spaces = ' ' * (height - i)
        stars = '*' * (2 * i - 1)
        print(spaces + stars)
    print()

def draw_pyramid_triangle(height):
    """绘制金字塔三角形（空心）"""
    print("空心等腰三角形:")
    for i in range(1, height + 1):
        spaces = ' ' * (height - i)
        if i == 1:
            # 第一行只有一个星号
            stars = '*'
        elif i == height:
            # 最后一行全是星号
            stars = '*' * (2 * i - 1)
        else:
            # 中间行只有两边有星号，中间是空格
            stars = '*' + ' ' * (2 * i - 3) + '*'
        print(spaces + stars)
    print()

def main():
    """主函数"""
    height = int(input("请输入三角形的高度: "))
    
    print(f"\n使用高度 {height} 绘制三角形:\n")
    
    draw_right_triangle(height)
    draw_isosceles_triangle(height)
    draw_pyramid_triangle(height)

if __name__ == "__main__":
    main()