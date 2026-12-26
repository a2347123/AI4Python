"""第 10 章：自定义模块示例。

模块（module）就是一个 .py 文件，文件名（去掉 .py）就是模块名：greeting.py -> greeting。
"""

# __all__：当别人执行 from greeting import * 时，只导出这里列出的名字
__all__ = ["say_hello", "say_bye"]

AUTHOR = "尚硅谷"


def say_hello(name: str) -> str:
    """向指定的人问好。"""
    return f"你好，{name}！"


def say_bye(name: str) -> str:
    """向指定的人道别。"""
    return f"再见，{name}！"


def _internal_helper() -> str:
    """下划线开头的函数：约定为内部使用，from ... import * 不会导出它。"""
    return "内部辅助函数"


# __name__ 的值：
#   - 直接运行本文件时，__name__ 是 "__main__"
#   - 被别的文件 import 时，__name__ 是模块名 "greeting"
if __name__ == "__main__":
    print("直接运行 greeting.py，此时 __name__ =", repr(__name__))
    print(say_hello("张三"))
    print(say_bye("张三"))
