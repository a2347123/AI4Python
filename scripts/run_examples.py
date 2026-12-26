"""运行 examples/ 下的全部示例脚本，并汇总每个示例的运行结果。

用法（在仓库根目录执行）：
    py scripts/run_examples.py                    # 运行全部示例（交互式示例自动喂入预设输入）
    py scripts/run_examples.py --chapter ch04     # 只运行第 4 章的示例
    py scripts/run_examples.py --non-interactive  # 跳过需要键盘输入的示例
    py scripts/run_examples.py --list             # 只列出全部示例，不运行
    py scripts/run_examples.py --verbose          # 打印每个示例的完整输出
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = ROOT / "examples"

# 交互式示例（使用 input() 读取键盘输入）的预设输入：相对路径 -> 标准输入内容
# tests/test_examples_smoke.py 也会复用这份映射，保证两边一致
INTERACTIVE_INPUTS: dict[str, str] = {
    "examples/ch03_core_basics/06_input_demo.py": "张三\n18\n65.2\n10\n20\n",
    "examples/ch04_flow_control/05_quiz_game.py": "print\nand\n解释型\n",
    "examples/ch05_functions/05_fitness_challenge.py": "30\n25\n20\n",
    "examples/ch06_containers/07_score_stats.py": "88\n95\n56\n72\nq\n",
}

# 以下文件是被示例 import 的模块/包内部文件，不是独立运行的示例入口
NON_ENTRY_FILES = {"examples/ch10_modules_packages/greeting.py"}
NON_ENTRY_PREFIXES = ("examples/ch10_modules_packages/order_app/",)


def discover_examples(chapter: str | None = None) -> list[Path]:
    """按路径排序返回所有示例入口脚本；chapter 形如 'ch04' 时只返回该章的示例。"""
    examples: list[Path] = []
    for path in sorted(EXAMPLES_DIR.rglob("*.py")):
        rel = path.relative_to(ROOT).as_posix()
        if path.name == "__init__.py" or rel in NON_ENTRY_FILES:
            continue
        if any(rel.startswith(prefix) for prefix in NON_ENTRY_PREFIXES):
            continue
        if chapter and f"/{chapter}_" not in f"/{rel}":
            continue
        examples.append(path)
    return examples


def run_example(path: Path) -> tuple[bool, float, str]:
    """运行单个示例，返回 (是否成功, 耗时秒数, 合并后的输出)。"""
    rel = path.relative_to(ROOT).as_posix()
    env = os.environ.copy()
    # 保证管道输出使用 UTF-8，避免 Windows 控制台默认 GBK 编码导致中文输出报错
    env["PYTHONUTF8"] = "1"
    # 关闭输出缓冲，让多进程示例里父进程/子进程的打印顺序保持自然
    env["PYTHONUNBUFFERED"] = "1"
    stdin = INTERACTIVE_INPUTS.get(rel, "")
    start = time.perf_counter()
    try:
        proc = subprocess.run(
            [sys.executable, str(path)],
            cwd=ROOT,
            input=stdin,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            env=env,
            timeout=180,
        )
    except subprocess.TimeoutExpired:
        return False, time.perf_counter() - start, "[超时] 运行超过 180 秒"
    output = proc.stdout
    if proc.stderr.strip():
        output += "\n[stderr]\n" + proc.stderr
    return proc.returncode == 0, time.perf_counter() - start, output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="运行 examples/ 下的示例脚本")
    parser.add_argument("--chapter", help="只运行指定章节，例如 ch04")
    parser.add_argument("--non-interactive", action="store_true", help="跳过交互式示例")
    parser.add_argument("--list", action="store_true", help="只列出示例，不运行")
    parser.add_argument("--verbose", "-v", action="store_true", help="打印每个示例的完整输出")
    args = parser.parse_args(argv)

    examples = discover_examples(args.chapter)
    if args.non_interactive:
        examples = [p for p in examples if p.relative_to(ROOT).as_posix() not in INTERACTIVE_INPUTS]

    if not examples:
        print("没有找到符合条件的示例。")
        return 1

    if args.list:
        for path in examples:
            rel = path.relative_to(ROOT).as_posix()
            tag = "（交互式）" if rel in INTERACTIVE_INPUTS else ""
            print(f"{rel} {tag}")
        print(f"\n共 {len(examples)} 个示例")
        return 0

    passed = 0
    failed: list[str] = []
    for index, path in enumerate(examples, start=1):
        rel = path.relative_to(ROOT).as_posix()
        ok, cost, output = run_example(path)
        status = "PASS" if ok else "FAIL"
        print(f"[{index:>2}/{len(examples)}] {status} {cost:5.2f}s  {rel}")
        if args.verbose or not ok:
            for line in output.rstrip().splitlines():
                print(f"    {line}")
        if ok:
            passed += 1
        else:
            failed.append(rel)

    print(f"\n结果：{passed}/{len(examples)} 个示例运行成功")
    if failed:
        print("失败的示例：")
        for rel in failed:
            print("  -", rel)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
