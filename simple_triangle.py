#!/usr/bin/env python3
"""
简单的三角形绘制程序
"""

def draw_triangle(height, style='right'):
    """
    绘制三角形
    
    参数:
    height: 三角形的高度
    style: 样式 ('right', 'isosceles', 'hollow')
    """
    if style == 'right':
        print("直角三角形:")
        for i in range(1, height + 1):
            print('*' * i)
            
    elif style == 'isosceles':
        print("等腰三角形:")
        for i in range(1, height + 1):
            spaces = ' ' * (height - i)
            stars = '*' * (2 * i - 1)
            print(spaces + stars)
            
    elif style == 'hollow':
        print("空心三角形:")
        for i in range(1, height + 1):
            if i == 1:
                # 顶点
                print(' ' * (height - 1) + '*')
            elif i < height:
                # 中间的空心部分
                spaces_outside = ' ' * (height - i)
                spaces_inside = ' ' * (2 * i - 3)
                print(spaces_outside + '*' + spaces_inside + '*')
            else:
                # 底边
                print('*' * (2 * i - 1))
    else:
        print("不支持的样式")

def main():
    print("三角形绘制程序")
    print("=" * 20)
    
    height = 6  # 设置默认高度
    
    # 绘制三种不同样式的三角形
    draw_triangle(height, 'right')
    print()
    
    draw_triangle(height, 'isosceles')
    print()
    
    draw_triangle(height, 'hollow')

if __name__ == "__main__":
    main()