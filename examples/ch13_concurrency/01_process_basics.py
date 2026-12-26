"""第 13 章：使用 multiprocessing.Process 创建进程、进程控制（join / terminate / daemon）。

重要：在 Windows 上创建子进程会「重新启动一个 Python 解释器并再次导入本文件」，
所以所有会创建进程的代码都必须放在 if __name__ == "__main__": 下面，
否则子进程会无限地再创建子进程。

运行：py examples/ch13_concurrency/01_process_basics.py
"""

import os
import time
from multiprocessing import Process


def speak(count: int) -> None:
    """子进程任务：每隔 0.2 秒说一次话。"""
    for i in range(1, count + 1):
        print(f"  [说话进程 pid={os.getpid()}] 说话 {i}", flush=True)
        time.sleep(0.2)


def study(count: int) -> None:
    """子进程任务：每隔 0.2 秒学习一次。"""
    for i in range(1, count + 1):
        print(f"  [学习进程 pid={os.getpid()}] 学习 {i}", flush=True)
        time.sleep(0.2)


def long_task(name: str, seconds: float) -> None:
    print(f"  [{name}] 开始（pid={os.getpid()}），预计 {seconds} 秒", flush=True)
    time.sleep(seconds)
    print(f"  [{name}] 结束", flush=True)


class MyProcess(Process):
    """继承 Process 类创建进程：重写 run() 方法。"""

    def __init__(self, name: str, count: int) -> None:
        super().__init__(name=name)
        self.count = count

    def run(self) -> None:  # 进程启动后自动执行 run()
        for i in range(1, self.count + 1):
            print(f"  [{self.name} pid={os.getpid()}] 执行第 {i} 次", flush=True)
            time.sleep(0.2)


def main() -> None:
    print("主进程 pid =", os.getpid())

    # ---------- 1. 创建并启动两个子进程（并发执行） ----------
    p1 = Process(target=speak, args=(3,), name="说话进程")
    p2 = Process(target=study, kwargs={"count": 3}, name="学习进程")
    p1.start()  # 启动子进程
    p2.start()
    print("两个子进程的 pid：", p1.pid, p2.pid)
    p1.join()   # 阻塞主进程，等 p1 执行完
    p2.join()
    print("两个子进程都结束了，exitcode =", p1.exitcode, p2.exitcode)

    # ---------- 2. join(timeout) 与 terminate ----------
    p = Process(target=long_task, args=("慢任务", 3.0))
    p.start()
    p.join(timeout=0.5)  # 最多等 0.5 秒
    print("等了 0.5 秒，慢任务还活着吗：", p.is_alive())
    p.terminate()        # 强制终止子进程
    p.join()             # 回收进程资源，确保它真的结束了
    print("terminate 之后还活着吗：", p.is_alive(), "exitcode =", p.exitcode)

    # ---------- 3. 守护进程 daemon：主进程结束时它会被自动结束 ----------
    d = Process(target=long_task, args=("守护进程", 10.0), daemon=True)
    d.start()
    time.sleep(0.3)
    print("主进程准备退出，此时守护进程还活着吗：", d.is_alive())
    # 主进程结束 → 守护进程自动终止；不需要（也不能）对它调用 join 等待完成

    # ---------- 4. 继承 Process 创建进程 ----------
    mp = MyProcess("继承进程", 2)
    mp.start()
    mp.join()
    print("继承方式创建的进程结束，exitcode =", mp.exitcode)


if __name__ == "__main__":
    main()
