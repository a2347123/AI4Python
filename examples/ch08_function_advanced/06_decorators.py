"""第 8 章：装饰器（decorator）—— 在不修改原函数代码的前提下，为函数增加额外功能。

运行：py examples/ch08_function_advanced/06_decorators.py
"""

import functools
import time
from collections.abc import Callable
from typing import Any

# 【复习提示 · 可省略的注解写法】
# 类型注解只给 Pylance / mypy 看，运行时完全不检查；本文件里这些写法都可以简化：
#   1) Callable[..., Any]  ==  裸 Callable（不写方括号时默认就是「参数任意、返回任意」）
#      例：Callable[[Callable[..., Any]], Callable[..., Any]] == Callable[[Callable], Callable]
#   2) wrapper(*args: Any, **kwargs: Any) -> Any 里的 : Any / -> Any 都可省略，
#      但要保留 *args、**kwargs（参数转发）和 return result（返回值转发）
#   3) 如果全部改写成裸 Callable，`from typing import Any` 这一行也可以删掉
#   4) 注意：装饰器外层的 Callable 不能整段省成 `-> Callable`，
#      否则就丢了「接收函数、返回函数」的结构
#      （完整写法有利于 Pylance 检查，下面各处只标出「可省略成什么」，保留当前写法便于对照）


# ---------- 1. 函数装饰器：本质是一个「接收函数、返回新函数」的高阶函数 ----------
# 可省略成：def log_call(func: Callable) -> Callable:
def log_call(func: Callable[..., Any]) -> Callable[..., Any]:
    """在调用前后打印日志。"""

    # @functools.wraps 保留原函数的 __name__、__doc__ 等信息
    @functools.wraps(func)
    # 可省略成：def wrapper(*args, **kwargs):（: Any 和 -> Any 都可省，*args/**kwargs 不能省）
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"[调用] {func.__name__}，参数：args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[返回] {func.__name__} -> {result!r}")
        return result

    return wrapper


# 可省略成：def timer(func: Callable) -> Callable:
def timer(func: Callable[..., Any]) -> Callable[..., Any]:
    """统计函数执行耗时（秒）。"""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:  # 注解可省（同 log_call）
        start = time.perf_counter()
        result = func(*args, **kwargs)
        cost = time.perf_counter() - start
        print(f"[耗时] {func.__name__} 执行了 {cost:.4f} 秒")
        return result

    return wrapper


# ---------- 2. 带参数的装饰器：再套一层用来接收装饰器自己的参数 ----------
# 可省略成：def repeat(times: int) -> Callable[[Callable], Callable]:
# （外层 Callable 不能整段省掉，写成 -> Callable 就丢了「返回一个装饰器」的含义）
def repeat(times: int) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """让被装饰的函数重复执行 times 次。"""

    # 可省略成：def decorator(func: Callable) -> Callable:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:  # 注解可省
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


# ---------- 3. 类装饰器：用类实现 __call__，让实例可以像函数一样被调用 ----------
class CountCalls:
    """记录被装饰函数被调用了多少次。"""

    # 可省略成：def __init__(self, func: Callable) -> None:
    def __init__(self, func: Callable[..., Any]) -> None:
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args: Any, **kwargs: Any) -> Any:  # 注解可省
        self.calls += 1
        print(f"[计数] {self.func.__name__} 第 {self.calls} 次被调用")
        return self.func(*args, **kwargs)


# ---------- 4. 使用装饰器 ----------
@log_call
def add(a: int, b: int) -> int:
    """计算两个数之和。"""
    return a + b


@timer
def slow_sum(n: int) -> int:
    total = 0
    for i in range(n):
        total += i
    return total


@repeat(3)
def say_hi(name: str) -> str:
    print(f"你好，{name}")
    return f"你好，{name}"


@CountCalls
def multiply(a: int, b: int) -> int:
    """计算两个数之积。"""
    return a * b


# 多个装饰器叠加：从下往上「包装」，执行时从外到内进入、从内到外返回
@log_call
@timer
def work(n: int) -> int:
    return sum(range(n))


def main() -> None:
    # 手动装饰的写法：add = log_call(add)，等价于在函数上加 @log_call
    print(add(1, 2))

    # 被装饰函数的元信息被正确保留
    print(add.__name__, add.__doc__)

    slow_sum(2_000_000)

    say_hi("张三")

    print(multiply(3, 4), "，累计调用次数：", multiply.calls)
    multiply(5, 6)
    print("累计调用次数：", multiply.calls)

    work(1_000_000)


if __name__ == "__main__":
    main()
