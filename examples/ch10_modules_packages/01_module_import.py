"""第 10 章：模块的 5 种导入方式。

运行：py examples/ch10_modules_packages/01_module_import.py
（cwd 不影响导入：Python 会把「当前脚本所在目录」放进 sys.path[0]）
"""

import sys

# 方式 1：import 模块名 —— 使用时写「模块名.内容」
import greeting

# 方式 2：import 模块名 as 别名
import greeting as g

# 方式 5：from 模块名 import * —— 只导入 greeting.__all__ 里列出的名字
# （导入排序工具会把 import * 统一排在这一行；重点是理解 __all__ 的作用）
from greeting import *  # noqa: F403

# 方式 3：from 模块名 import 具体内容1, 具体内容2
from greeting import say_bye, say_hello

# 方式 4：from 模块名 import 具体内容 as 别名
from greeting import say_hello as hi


def main() -> None:
    print("当前脚本的 __name__：", repr(__name__))
    print("sys.path[0]（脚本所在目录）：", sys.path[0])
    print("greeting 模块文件：", greeting.__file__)
    print("greeting 模块名：", greeting.__name__)
    print("greeting.__all__：", greeting.__all__)

    print(say_hello("张三"))        # 方式 3
    print(say_bye("李四"))          # 方式 3
    print(hi("王五"))               # 方式 4
    print(greeting.say_hello("赵六"))  # 方式 1
    print(g.say_hello("钱七"))       # 方式 2

    # 方式 5：AUTHOR 不在 __all__ 里，所以 from greeting import * 不会导入它
    print("AUTHOR 是否被 * 导入：", "AUTHOR" in globals())
    print("但可以通过模块名访问：", greeting.AUTHOR)
    # 同理，下划线开头的 _internal_helper 也不会被 * 导入
    print("_internal_helper 是否被 * 导入：", "_internal_helper" in globals())


if __name__ == "__main__":
    main()
