"""第 12 章：读取文件（read / readline / for 遍历 / readlines / with）。

操作文件的标准流程：打开文件 -> 读写内容 -> 关闭文件；
推荐用 with 语句打开文件，代码块结束时自动关闭，即使中途出错也会关闭。
运行：py examples/ch12_file_io/01_read_file.py
"""

from pathlib import Path

# 相对路径的写法取决于「当前工作目录」，所以这里用 __file__ 算出绝对路径，避免受 cwd 影响
DATA_FILE = Path(__file__).resolve().parent / "data" / "sample.txt"


def main() -> None:
    print("文件绝对路径：", DATA_FILE)
    print("文件是否存在：", DATA_FILE.exists())

    # ---------- 1. read()：一次读取全部内容 ----------
    # mode="rt" 显式表示「文本读取」（r 读取，t 文本；不写 mode 时默认就是 rt）
    with open(DATA_FILE, "rt", encoding="utf-8") as f:  # noqa: UP015
        content = f.read()
    print("---- read() 全部内容 ----")
    print(content)
    print("字符数：", len(content))

    # read(n)：读取 n 个字符；读完后文件指针停在第 n 个字符后面
    with open(DATA_FILE, encoding="utf-8") as f:
        print("前 8 个字符：", repr(f.read(8)))
        print("接下来 5 个字符：", repr(f.read(5)))
        print("当前位置：", f.tell())

    # ---------- 2. readline()：每次读取一行 ----------
    with open(DATA_FILE, encoding="utf-8") as f:
        print("第 1 行：", repr(f.readline()))
        print("第 2 行：", repr(f.readline()))

    # 循环 + readline 逐行读取，直到读到空字符串（文件末尾）
    with open(DATA_FILE, encoding="utf-8") as f:
        lines = []
        while True:
            line = f.readline()
            if not line:  # 空字符串说明读完了
                break
            lines.append(line.rstrip("\n"))
    print("readline 循环读取到：", lines)

    # ---------- 3. for 循环直接遍历文件对象（推荐：每次只读一行，内存友好） ----------
    with open(DATA_FILE, encoding="utf-8") as f:
        for index, line in enumerate(f, start=1):
            print(f"{index}: {line.rstrip()}")

    # ---------- 4. readlines()：一次读取所有行，返回列表 ----------
    with open(DATA_FILE, encoding="utf-8") as f:
        all_lines = f.readlines()
    print("readlines()：", all_lines)
    print("去掉换行符：", [line.strip() for line in all_lines])

    # ---------- 5. 二进制读取 rb：得到 bytes 类型 ----------
    with open(DATA_FILE, "rb") as f:
        raw = f.read()
    print("二进制读取：", type(raw).__name__, len(raw), "字节，前 12 字节：", raw[:12])

    # ---------- 6. 关于 encoding ----------
    # 不写 encoding 时使用系统默认编码（Windows 中文系统是 gbk），
    # 读写中文文本时一定显式指定 encoding="utf-8"，避免乱码或 UnicodeDecodeError


if __name__ == "__main__":
    main()
