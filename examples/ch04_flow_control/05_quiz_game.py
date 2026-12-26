"""第 4 章综合案例：答题闯关挑战赛（交互式示例）。

运行：py examples/ch04_flow_control/05_quiz_game.py
玩法：共 3 关，每关最多尝试 3 次；输入 q 可随时退出。

说明：为了让核心逻辑方便测试，play() 的输入/输出函数都做成了参数，
默认就是内置的 input / print；直接运行时和普通的 input() 没有区别。
"""

from collections.abc import Callable

QUIZ = [
    ("Python 中用于输出内容的函数是？", "print"),
    ("Python 中表示逻辑「并且」的关键字是？", "and"),
    ("Python 属于编译型还是解释型语言？", "解释型"),
]


def play(
    quiz: list[tuple[str, str]] | None = None,
    max_tries: int = 3,
    input_fn: Callable[[str], str] = input,
    print_fn: Callable[..., None] = print,
) -> bool:
    """答题闯关。全部通关返回 True，中途失败或退出返回 False。"""
    quiz = QUIZ if quiz is None else quiz
    print_fn("欢迎来到答题闯关挑战赛（输入 q 可随时退出）\n")

    for level, (question, answer) in enumerate(quiz, start=1):
        print_fn(f"******** 第 {level} 关 ********")
        tries = 1
        while tries <= max_tries:
            user_input = input_fn(f"题目：{question} ")
            if user_input == answer:
                print_fn("回答正确！\n")
                break
            if user_input == "":
                print_fn("输入不能为空，请重新作答！\n")
                continue
            if user_input == "q":
                print_fn("已退出游戏！\n")
                return False
            leave = max_tries - tries
            if leave > 0:
                print_fn(f"回答错误，您还剩 {leave} 次机会！\n")
                tries += 1
            else:
                print_fn(f"挑战失败，本题的正确答案是：{answer}，游戏结束！")
                return False

    print_fn("恭喜您，全部通关！")
    return True


def main() -> None:
    play()


if __name__ == "__main__":
    main()
