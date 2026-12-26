"""第 6 章小练习：学生成绩统计（交互式示例）。

运行：py examples/ch06_containers/07_score_stats.py
循环输入学生成绩，输入 q 结束；然后输出人数、最高分、最低分、平均分、及格人数等。
"""

from collections.abc import Callable


def summarize(scores: list[float]) -> dict[str, float]:
    """对成绩列表做统计，返回统计结果字典。"""
    return {
        "人数": len(scores),
        "最高分": max(scores),
        "最低分": min(scores),
        "平均分": round(sum(scores) / len(scores), 2),
        "及格人数": sum(1 for s in scores if s >= 60),
        "优秀人数": sum(1 for s in scores if s >= 90),
    }


def main(
    input_fn: Callable[[str], str] = input,
    print_fn: Callable[..., None] = print,
) -> None:
    scores: list[float] = []
    while True:
        text = input_fn("请输入成绩（输入 q 结束）：").strip()
        if text.lower() == "q":
            break
        try:
            score = float(text)
        except ValueError:
            print_fn("输入有误，请输入数字或 q")
            continue
        if not 0 <= score <= 100:
            print_fn("成绩应在 0~100 之间")
            continue
        scores.append(score)

    if not scores:
        print_fn("没有录入任何成绩，程序结束")
        return

    result = summarize(scores)
    print_fn("------ 成绩统计 ------")
    for key, value in result.items():
        print_fn(f"{key}：{value}")
    print_fn(f"及格率：{result['及格人数'] / result['人数']:.1%}")
    print_fn(f"从低到高排序：{sorted(scores)}")
    print_fn(f"去重后的成绩：{sorted(set(scores))}")


if __name__ == "__main__":
    main()
