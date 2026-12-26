"""第 14 章综合案例：并发「下载图片」（模拟网络请求，不需要联网）。

用 asyncio.Semaphore 限制同时进行的任务数量，避免一次发出过多请求。
真实项目中，把 asyncio.sleep 换成 aiohttp / httpx 等异步网络库发请求即可。
运行：py examples/ch14_coroutine/02_async_practice.py
"""

import asyncio
import random
import time

IMAGES = ["cat.jpg", "dog.jpg", "bird.jpg", "fish.jpg", "tiger.jpg", "panda.jpg"]


async def download(name: str, delay: float) -> str:
    """模拟下载一张图片：用 asyncio.sleep 模拟网络等待。"""
    print(f"  开始下载 {name}")
    await asyncio.sleep(delay)
    print(f"  下载完成 {name}")
    return f"{name}（模拟耗时 {delay:.2f}s）"


async def download_limited(name: str, delay: float, semaphore: asyncio.Semaphore) -> str:
    """用信号量限制并发数：同一时刻最多只有 semaphore 的初始值个任务在下载。"""
    async with semaphore:
        return await download(name, delay)


async def main() -> None:
    random.seed(7)  # 固定随机种子，便于重复观察结果
    delays = {name: round(random.uniform(0.1, 0.5), 2) for name in IMAGES}
    print("每张图片的模拟下载耗时：", delays)

    # ---------- 1. 串行下载：一张下完再下一张 ----------
    start = time.perf_counter()
    for name in IMAGES:
        await download(name, delays[name])
    serial_cost = time.perf_counter() - start
    print(f"串行下载 {len(IMAGES)} 张图片总耗时：{serial_cost:.2f} 秒\n")

    # ---------- 2. 并发下载：最多同时下载 3 张 ----------
    semaphore = asyncio.Semaphore(3)
    start = time.perf_counter()
    tasks = [download_limited(name, delays[name], semaphore) for name in IMAGES]
    results = await asyncio.gather(*tasks)
    concurrent_cost = time.perf_counter() - start
    print("下载结果：", results)
    print(f"并发下载 {len(IMAGES)} 张图片总耗时：{concurrent_cost:.2f} 秒")
    print(f"串行 / 并发 ≈ {serial_cost / concurrent_cost:.1f} 倍")


if __name__ == "__main__":
    asyncio.run(main())
