"""第 12 章：目录操作（os 模块、os.path 与 pathlib）。

注意：删除目录的操作有风险，本示例只在系统临时目录里演示。
运行：py examples/ch12_file_io/03_directory_ops.py
"""

import os
import tempfile
from pathlib import Path


def main() -> None:
    # ---------- 1. 路径相关 ----------
    here = Path(__file__).resolve().parent
    print("当前脚本所在目录：", here)
    print("当前工作目录：", os.getcwd())
    print("路径拼接：", os.path.join("data", "2026", "score.txt"))
    print("拆分文件名和扩展名：", os.path.splitext("report.pdf"))
    print("Path 拼接：", here / "data" / "sample.txt")
    sample = here / "data" / "sample.txt"
    print("文件名：", sample.name, "| 后缀：", sample.suffix, "| 父目录：", sample.parent.name)

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # ---------- 2. 创建目录 ----------
        one = root / "one"
        os.mkdir(one)                    # 创建单级目录
        deep = root / "a" / "b" / "c"
        os.makedirs(deep)                # 创建多级目录
        print("mkdir 后存在：", one.exists(), "| makedirs 后存在：", deep.is_dir())

        # ---------- 3. 判断路径 ----------
        demo = root / "demo.txt"
        demo.write_text("hello", encoding="utf-8")
        print("os.path.exists：", os.path.exists(demo), os.path.exists(deep))
        print("os.path.isdir：", os.path.isdir(demo), os.path.isdir(deep))
        print("os.path.isfile：", os.path.isfile(demo), os.path.isfile(deep))

        # ---------- 4. 扫描目录 ----------
        (deep / "leaf.txt").write_text("叶子", encoding="utf-8")
        print("os.listdir：", sorted(os.listdir(root)))
        print("os.scandir 扫描一级目录：")
        for entry in os.scandir(root):
            kind = "目录" if entry.is_dir() else "文件"
            print(f"  {entry.name}（{kind}）")

        # ---------- 5. os.walk：递归遍历所有子目录和文件 ----------
        print("os.walk 递归遍历：")
        for dirpath, dirnames, filenames in os.walk(root):
            rel = Path(dirpath).relative_to(root)
            print(f"  目录={rel} | 子目录={dirnames} | 文件={filenames}")

        # ---------- 6. pathlib 的 rglob：递归查找文件 ----------
        print("所有 .txt 文件：", sorted(p.name for p in root.rglob("*.txt")))

        # ---------- 7. 删除目录 ----------
        # os.rmdir：只能删除「空目录」（one 是空的；deep 里还有 leaf.txt，所以不能直接删）
        os.rmdir(one)
        print("rmdir 删除空目录 one：", not one.exists())
        # os.removedirs：从最里层开始删空目录，父目录如果也空了就继续往上删
        empty_chain = root / "x" / "y" / "z"
        os.makedirs(empty_chain)
        os.removedirs(empty_chain)
        print("removedirs 后 x 目录存在吗：", (root / "x").exists())

        # 删除非空目录需要 shutil.rmtree（危险操作，仅对临时目录演示）
        # 千万不要对来路不明的路径执行删除！


if __name__ == "__main__":
    main()
