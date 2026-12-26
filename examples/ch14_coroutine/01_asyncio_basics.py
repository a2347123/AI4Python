"""第 14 章：协程基础 —— async def、await、asyncio.run、gather、create_task。

协程：在「单线程」里通过「遇到等待就主动让出」的方式实现并发，特别适合 I/O 密集型任务。
运行：py examples/ch14_coroutine/01_asyncio_basics.py
"""

import asyncio
import time


async def say(text: str, delay: float) -> str:
    """协程函数：用 async def 定义。调用它不会立刻执行，而是返回一个「协程对象」。"""
    print(f"  开始：{text}")
    await asyncio.sleep(delay)  # 模拟耗时的 I/O 等待；await 期间事件循环可以去执行其他任务
    print(f"  结束：{text}")
    return text


async def fail() -> None:
    await asyncio.sleep(0.05)
    raise ValueError("任务内部出错了")


async def main() -> None:
    # ---------- 1. 协程函数 vs 协程对象 ----------
    coro = say("你好", 0.1)
    print("调用协程函数得到的类型：", type(coro).__name__)  # coroutine
    result = await coro  # 用 await 执行协程对象，并拿到它的返回值
    print("协程的返回值：", result)

    # ---------- 2. 多个任务同步（串行）执行 ----------
    # 一个 await 完成后才执行下一个，总耗时 = 各任务耗时之和
    start = time.perf_counter()
    await say("任务1", 0.3)
    await say("任务2", 0.3)
    await say("任务3", 0.3)
    print(f"串行执行 3 个任务耗时：{time.perf_counter() - start:.2f} 秒")

    # ---------- 3. 多个任务异步（并发）执行：asyncio.gather ----------
    # 把多个协程同时交给事件循环，总耗时 ≈ 最慢的那个任务
    start = time.perf_counter()
    results = await asyncio.gather(
        say("任务A", 0.3),
        say("任务B", 0.2),
        say("任务C", 0.1),
    )
    print("gather 按提交顺序返回结果：", results)
    print(f"并发执行 3 个任务耗时：{time.perf_counter() - start:.2f} 秒")

    # ---------- 4. asyncio.create_task：把协程包装成任务，立即安排执行 ----------
    start = time.perf_counter()
    task1 = asyncio.create_task(say("任务X", 0.2))
    task2 = asyncio.create_task(say("任务Y", 0.2))
    print("  （主协程继续做别的事）")
    await asyncio.sleep(0.05)
    print("等待任务结果：", await task1, await task2)
    print(f"create_task 耗时：{time.perf_counter() - start:.2f} 秒")

    # ---------- 5. 任务中的异常 ----------
    try:
        await fail()
    except ValueError as exc:
        print("捕获到协程任务抛出的异常：", exc)

    # gather 中某个任务抛异常时，默认会把异常抛给 await gather 的地方
    try:
        await asyncio.gather(say("正常任务", 0.1), fail())
    except ValueError as exc:
        print("gather 捕获到异常：", exc)

    # return_exceptions=True：把异常当作结果返回，不影响其他任务
    results = await asyncio.gather(say("正常任务", 0.1), fail(), return_exceptions=True)
    print("return_exceptions 的结果：", results)

    # ---------- 6. 超时控制 ----------
    try:
        await asyncio.wait_for(say("慢任务", 1.0), timeout=0.2)
    except TimeoutError:
        print("慢任务超时了")


if __name__ == "__main__":
    # asyncio.run 会：1. 创建事件循环  2. 把协程包装成任务交给事件循环  3. 启动事件循环直到任务完成
    asyncio.run(main())
