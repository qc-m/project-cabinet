from dataclasses import dataclass
from math import sqrt
import re
from numpy import linspace
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.colors import TABLEAU_COLORS

rcParams['font.sans-serif'] = ['Microsoft YaHei']
__author__=("mqc")

# define of dataclasses:
@dataclass
class Point:
    x:float
    y:float
    
@dataclass
class linear_equation:
    k:float
    b:float

@dataclass
class quadratic_equation:#y=ax²+bx+c
    a:float
    b:float
    c:float

# functions:
def get_axis_of_symmetry(equation:quadratic_equation):
    copy=quadratic_equation(equation.a,equation.b,0)
    points=get_points_by_equation(copy)
    if len(points)==1:
        return points[0][0]
    elif len(points)==2:
        return (points[0][0]+points[1][0])/2
    
    
def get_vertex(equation:quadratic_equation):
    a, b, c = equation.a,equation.b,equation.c
    x = -b/(2 * a)
    y = a*(x**2)+b*x+c
    return Point(x, y)
    
def get_parabola_by_three_points(a:Point,b:Point,c:Point):
    try:
        x1,y1=a.x,a.y
        x2,y2=b.x,b.y
        x3,y3=c.x,c.y
        D = x1**2 * (x2 - x3) - x1 * (x2**2 - x3**2) + (x2**2 * x3 - x3**2 * x2)
        D_a = y1 * (x2 - x3) - x1 * (y2 - y3) + (y2 * x3 - y3 * x2)
        D_b = x1**2 * (y2 - y3) - y1 * (x2**2 - x3**2) + (x2**2 * y3 - x3**2 * y2)
        D_c = x1**2 * (x2 * y3 - x3 * y2) - x1 * (x2**2 * y3 - x3**2 * y2) + y1 * (x2**2 * x3 - x3**2 * x2)
        a = D_a / D
        b = D_b / D
        c = D_c / D
        result=f"y="
    except Exception:
        return {"result":""}
    if a==1: pass
    elif a==-1: result+="-"
    else: result+=str(a)
    result+="x²"
    
    if b==0:#b为0
        pass
    elif b==1:
        result+="+x"
    elif b==-1:
        result+="-x"
    elif b>0:#b为正数
        result+="+"+str(b)+"x"
    else:#b为负数
        result+=str(b)+"x"
        
    if c==0:
        return {"a":a,"b":b,"c":c,"result":result}
    elif c>0:
        result+="+"
        result+=str(c)
    else:
        result+=str(c)
    
    return {"a":a,"b":b,"c":c,"result":result}
def get_line_by_two_points(a:Point,b:Point):
    if a.x==b.x:
        return {"result":f"x={a.x}"}
    # get k by (y1-y2)/(x1-x2)
    
    k=(a.y-b.y)/(a.x-b.x)
    b=a.y-k*(a.x)
    if int(k)==k:k=int(k)
    if int(b)==b:b=int(b)
    result="y="
    
    if k==1:result+="x"
    elif k==-1:result+="-x"
    else:result+=str(k)+"x"

    if b==0:pass
    elif b>0:result+="+"+str(b)
    else :result+=str(b)
    
    return {"k":k,"b":b,"result":result}

def get_points_by_equation(equation:quadratic_equation|linear_equation):
    if isinstance(equation,quadratic_equation):
        b,a,c=equation.b,equation.a,equation.c
        root=b**2-4*a*c
        if root==0:
            return [(-b/(2*a),0)]
        elif root<0:
            return []
        else:
            sqrt_delta = sqrt(root)
            r1=(-b+sqrt_delta)/(2*a)
            r2=(-b-sqrt_delta)/(2*a)
            return [(r1,0),(r2,0)]
    elif isinstance(equation,linear_equation):
        b=equation.b
        k=equation.k
        if k==0:
            return []
        else:
            return [((-b)/k, 0)]
    

def parse_equation(equation_str: str) -> quadratic_equation | linear_equation:
    equation_str = equation_str.replace(" ", "").lower()
    # 在遇到y=-x²和y=x²时解析出现问题
    # 我们采取一种“最简便”的方法
    equation_str = equation_str.replace("-x²", "-1x²").replace("x²", "1x²")
    
    if not equation_str.startswith("y="):
        raise ValueError("方程必须以 'y=' 开头")
    expr = equation_str[2:]

    # 二次方程解析
    if "x²" in expr:

        parts = expr.split("x²")
        a_part = parts[0] or "1"  # 默认系数1
        # 处理a的符号
        a = 1.0
        if a_part == "+":
            a=1
        elif a_part == "-":
            a = -1.0
        else:
            a = float(a_part)
        # 剩余部分（bx + c）
        remaining = parts[1]
        b, c = 0.0, 0.0
        # 解析bx
        if "x" in remaining:
            bx_parts = remaining.split("x", 1)
            b_part = bx_parts[0] or "+1"  # 默认+1x
            try:
                b = float(b_part)
            except ValueError:
                if b_part=="+":b=1
                elif b_part=="-":b=-1
            remaining = bx_parts[1] if len(bx_parts) > 1 else ""
        # 解析c
        if remaining:
            c = float(remaining)
        
        return quadratic_equation(a, b, c)
    
    elif "x" in expr:
        parts = expr.split("x")
        k = float(parts[0]) if parts[0] not in ["", "+"] else 1.0
        if parts[0] == "-": k = -1.0
        
        b_str = parts[1] if len(parts) > 1 else ""
        b = float(b_str) if b_str else 0.0
        
        return linear_equation(k, b)
def draw_equation(equations: list,xlim:tuple,ylim:tuple):
    """在同一坐标系绘制多个函数"""
    plt.figure(figsize=(10, 6))
    colors = list(TABLEAU_COLORS.keys())

    x_min, x_max = -10, 10  # 默认范围
    for eq in equations:
        if isinstance(eq, quadratic_equation):
            vertex = get_vertex(eq)
            x_min = min(x_min, vertex.x - 5)
            x_max = max(x_max, vertex.x + 5)
    
    x = linspace(x_min, x_max, 500)
    
    for i, eq in enumerate(equations):
        color = colors[i % len(colors)]
        
        if isinstance(eq, quadratic_equation):
            y = eq.a * x**2 + eq.b * x + eq.c
            label = f"y = {eq.a}x² + {eq.b}x + {eq.c}"
            plt.plot(x, y, color=color, label=label, linewidth=2)
        else:
            y1 = eq.k * x_min + eq.b
            y2 = eq.k * x_max + eq.b
            label = f"y = {eq.k}x + {eq.b}"
            plt.plot([x_min, x_max], [y1, y2], color=color, label=label, linewidth=2)
        roots = get_points_by_equation(eq)
        for root in roots:
            plt.scatter(root[0], root[1], color=color, s=5, edgecolors='w')
    
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.xlabel("x轴", fontsize=12)
    plt.ylabel("y轴", fontsize=12)
    plt.title("多函数对比", fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend(loc='best', fontsize=10)
    
    # 使 x 和 y 轴的单位长度一致
    plt.xlim(*(xlim[::-1]))  # 设置 x 轴范围
    plt.ylim(*(ylim[::-1]))  # 设置 y 轴范围
    plt.gca().set_aspect('equal', adjustable='box')  # 保持比例一致
    plt.tight_layout()
    plt.show()

def main():
    print("基础信息：")
    print(f"作者：{__author__}")
    print(f"当前时间轴：{__import__('time').time()}")
    print("最近更新时间:2025年8月12日16:11:40")
    print("本版本发布：是")
    while True:
        
        print("选项：")
        print("1. 计算抛物线方程（三个点）")
        print("2. 计算直线方程（两个点）")
        print("3. 求方程的根（直接输入方程）")
        print("4. 求二次方程顶点")
        print("5. 求二次方程对称轴")
        print("6. 函数可视化")
        print("7. 退出")
        
        choice = input(">>>")
        
        if choice == "1":
            try:
                points = []
                print("输入三个点坐标（格式：x,y）：")
                for i in range(3):
                    x, y = map(float, input(f"点{i+1} >>> ").split(","))
                    points.append(Point(x, y))
                
                result = get_parabola_by_three_points(*points)
                print(f"结果：{result['result']}")
            except ValueError:
                print("输入格式错误！示例：1,0")
        
        elif choice == "2":
            try:
                print("输入两个点坐标（格式：x,y）：")
                x1, y1 = map(float, input("点1 >>> ").split(","))
                x2, y2 = map(float, input("点2 >>> ").split(","))
                
                result = get_line_by_two_points(Point(x1, y1), Point(x2, y2))
                print(f"结果：{result['result']}")
            except ValueError:
                print("输入格式错误！示例：1,0")
            except ZeroDivisionError:
                print("两点x坐标相同，无法计算斜率！")
        
        elif choice == "3":
            equation_str = input("输入方程> ")
            try:
                equation = parse_equation(equation_str)
                roots = get_points_by_equation(equation)
                
                if not roots:
                    print("与x轴无交点")
                else:
                    print("交点：", ", ".join(f"({x}, {y:})" for x, y in roots))
            except ValueError as e:
                print(f"错误：{e}")
        
        elif choice == "4":
            equation_str = input("输入二次方程>>>")
            try:
                equation = parse_equation(equation_str)
                result=get_vertex(equation)
                print(f"该二次方程顶点：({result.x},{result.y})")
            except Exception as e:
                print("出现错误！请确保输入格式正确！")
                
        elif choice == "5":
            equation_str = input("输入二次方程>>>")
            try:
                equation = parse_equation(equation_str)
                result=get_axis_of_symmetry(equation)
                print(f"该二次方程对称轴：x={result}")
            except Exception:
                print("出现错误！请确保输入格式正确！")
        elif choice == "6":
            equations=[]
            while True:
                equation_str = input("依次输入方程(q退出)>>>")
                if equation_str=="q":
                    x_max=float(input("输入x轴最大值："))
                    x_min=float(input("输入x轴最小值："))
                    y_max=float(input("输入y轴最大值："))
                    y_min=float(input("输入y轴最小值："))
                    x_lim=(x_max,x_min)
                    y_lim=(y_max,y_min)
                    break
                try:
                    equation = parse_equation(equation_str)
                    equations.append(equation)
                except Exception as e:
                    print(f"输入方程格式错误: {e}")
            if equations: draw_equation(equations,x_lim,y_lim)
        elif choice=="7":
            break
        elif choice=="8":
            breakpoint()
        else:
            print("无效选项！请重新输入")
        input("按下回车键继续...")
def test():
    assert Point(1, 2).x == 1, "Point类错误"
    assert linear_equation(2, -3).k == 2, "linear_equation类错误"
    assert quadratic_equation(1, -4, 4).a == 1, "quadratic_equation类错误"

    eq1 = parse_equation("y=x²+2x+1")
    assert (eq1.a, eq1.b, eq1.c) == (1, 2, 1), "二次方程解析错误"
    eq2 = parse_equation("y=3x-5")
    assert (eq2.k, eq2.b) == (3, -5), "一次方程解析错误"

    assert get_vertex(quadratic_equation(1, -4, 4)) == Point(2, 0), "顶点计算错误"
    assert get_points_by_equation(quadratic_equation(1, -5, 6)) == [(3, 0), (2, 0)], "二次方程求根错误"
    assert get_line_by_two_points(Point(0,0), Point(1,1))["result"] == "y=x", "直线方程错误"
# main:
if __name__ == "__main__":
    main()

