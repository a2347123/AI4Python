"""第 5 章综合案例：健身打卡挑战赛（交互式示例）。

运行：py examples/ch05_functions/05_fitness_challenge.py
输入 3 天的运动量，程序统计总数、平均值并判断是否达标。
"""

from collections.abc import Callable


def calc_total(*nums: int) -> int:
    """计算总运动量（个）：可变参数接收任意多天的数据。"""
    return sum(nums)


def calc_avg(total: float, days: int = 7) -> float:
    """计算平均值：天数默认是 7 天。"""
    return total / days


def check_success(total: int, goal: int = 120) -> str:
    """判断挑战是否成功：目标值默认是 120。"""
    if total >= goal:
        return "恭喜，挑战成功！"
    return "抱歉，挑战失败！"


def main(
    title: str = "俯卧撑",
    duration: int = 3,
    goal: int = 40,
    input_fn: Callable[[str], str] = input,
    print_fn: Callable[..., None] = print,
) -> None:
    print_fn(f"【{title}】【{duration} 天】挑战赛，请输入每天的数量")
    nums = []
    for day in range(1, duration + 1):
        nums.append(int(input_fn(f"第 {day} 天：")))

    total = calc_total(*nums)
    avg = calc_avg(total, duration)
    result = check_success(total, goal)

    print_fn(f"【{title}】【{duration} 天】健身总结")
    print_fn(f"总数：{total}，平均值：{avg:.1f}")
    print_fn(result)


if __name__ == "__main__":
    main()
