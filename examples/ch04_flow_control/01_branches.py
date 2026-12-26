"""第 4 章：分支结构（单分支、双分支、多分支、嵌套分支）。

运行：py examples/ch04_flow_control/01_branches.py
"""


def life_stage(age: int) -> str:
    """多分支：根据年龄判断所处的人生阶段。"""
    if age <= 10:
        return "幼儿"
    elif age <= 18:
        return "青少年"
    elif age <= 30:
        return "青年"
    elif age <= 50:
        return "中年"
    elif age <= 60:
        return "中老年"
    else:
        return "老年"


def grade(score: float) -> str:
    """嵌套分支：先判断是否及格，再细分等级。"""
    if score < 0 or score > 100:
        return "分数不合法"
    if score >= 60:
        if score >= 90:
            return "优秀"
        elif score >= 80:
            return "良好"
        elif score >= 70:
            return "中等"
        else:
            return "及格"
    else:
        return "不及格"


def main() -> None:
    # 单分支：条件成立时才执行
    age = 20
    if age >= 18:
        print("单分支：你是成年人，成年人的世界虽不容易，但很精彩！")

    # 双分支：二选一
    if age >= 18:
        print("双分支：你是成年人")
    else:
        print("双分支：你是未成年人")

    # 条件表达式（三元表达式）：简单的二选一可以写成一行
    print("成年" if age >= 18 else "未成年")

    # 多分支：多个条件依次判断，最多命中一个
    for age in (8, 18, 25, 45, 70):
        print(f"{age} 岁 -> {life_stage(age)}")

    # 嵌套分支
    for score in (95, 85, 75, 65, 40, 120):
        print(f"{score} 分 -> {grade(score)}")


if __name__ == "__main__":
    main()
