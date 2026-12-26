"""第 12 章：写入文件（w / x / a / r+ / w+ / a+）与 flush。

说明：为了不弄脏仓库，本示例在系统的临时目录里创建文件，退出 with 后自动清理。
运行：py examples/ch12_file_io/02_write_file.py
"""

import tempfile
from pathlib import Path


def show(path: Path) -> str:
    return repr(path.read_text(encoding="utf-8"))


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        path = tmp_path / "note.txt"

        # ---------- 1. w 模式：写入 ----------
        # 文件不存在就创建；文件已存在则先清空，再写入
        with open(path, "w", encoding="utf-8") as f:
            f.write("第一行\n")
            f.writelines(["第二行\n", "第三行\n"])
        print("w 写入后：", show(path))

        with open(path, "w", encoding="utf-8") as f:
            f.write("覆盖了原来的内容")
        print("再次 w 写入后：", show(path))

        # ---------- 2. x 模式：只创建新文件 ----------
        # 文件已存在时抛出 FileExistsError，不会覆盖原文件
        try:
            with open(path, "x", encoding="utf-8"):
                pass
        except FileExistsError as exc:
            print("x 模式写入已存在的文件：", type(exc).__name__, exc)

        new_file = tmp_path / "created.txt"
        with open(new_file, "x", encoding="utf-8") as f:
            f.write("用 x 模式新建的文件")
        print("x 新建成功：", show(new_file))

        # ---------- 3. a 模式：追加 ----------
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n追加的一行")
        print("a 追加后：", show(path))

        # ---------- 4. 组合模式（可读可写） ----------
        # r+：文件必须存在；写入位置从开头开始（覆盖原有内容），读取前要 seek(0)
        with open(path, "r+", encoding="utf-8") as f:
            f.write("改")
            f.seek(0)
            print("r+ 模式：", repr(f.read()))

        # w+：清空后写入，然后可以读
        with open(new_file, "w+", encoding="utf-8") as f:
            f.write("hello")
            f.seek(0)
            print("w+ 模式：", repr(f.read()))

        # a+：尾部追加，然后可以读（读取前要 seek(0) 回到开头）
        with open(new_file, "a+", encoding="utf-8") as f:
            f.write(" world")
            f.seek(0)
            print("a+ 模式：", repr(f.read()))

        # ---------- 5. flush：把缓冲区的内容立刻刷到磁盘 ----------
        flush_file = tmp_path / "flush_demo.txt"
        f = open(flush_file, "w", encoding="utf-8")
        try:
            f.write("这一行还在缓冲区")
            print("flush 之前读：", show(flush_file))
            f.flush()
            print("flush 之后读：", show(flush_file))
        finally:
            f.close()  # 手动打开的文件要记得关闭

        # write() 返回写入的字符数
        with open(path, "w", encoding="utf-8") as f:
            count = f.write("abc张三")
        print("write() 返回值（字符数）：", count)


if __name__ == "__main__":
    main()
