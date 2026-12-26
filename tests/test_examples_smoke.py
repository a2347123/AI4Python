"""冒烟测试：逐个运行 examples/ 下的全部示例脚本，确认它们都能正常退出（退出码 0）。

运行：
    py -m unittest discover -s tests -v
    # 或安装开发依赖后：pytest
"""

from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.run_examples import INTERACTIVE_INPUTS, discover_examples  # noqa: E402


class ExampleSmokeTest(unittest.TestCase):
    """所有示例脚本都应该能独立运行成功。"""

    def test_enough_examples_discovered(self) -> None:
        examples = discover_examples()
        self.assertGreaterEqual(len(examples), 50, "示例数量似乎不对，检查 discover_examples()")
        chapters = {p.relative_to(ROOT).parts[1] for p in examples}
        for expected in (
            "ch02_getting_started",
            "ch03_core_basics",
            "ch04_flow_control",
            "ch05_functions",
            "ch06_containers",
            "ch07_oop",
            "ch08_function_advanced",
            "ch09_exceptions",
            "ch10_modules_packages",
            "ch11_iterators_generators",
            "ch12_file_io",
            "ch13_concurrency",
            "ch14_coroutine",
        ):
            self.assertIn(expected, chapters)

    def test_all_examples_run(self) -> None:
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"
        env["PYTHONUNBUFFERED"] = "1"
        for path in discover_examples():
            rel = path.relative_to(ROOT).as_posix()
            with self.subTest(example=rel):
                proc = subprocess.run(
                    [sys.executable, str(path)],
                    cwd=ROOT,
                    input=INTERACTIVE_INPUTS.get(rel, ""),
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    capture_output=True,
                    env=env,
                    timeout=180,
                )
                message = f"{rel} 运行失败（退出码 {proc.returncode}）\n{proc.stderr[-3000:]}"
                self.assertEqual(proc.returncode, 0, msg=message)


if __name__ == "__main__":
    unittest.main()
