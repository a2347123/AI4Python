# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目性质

Python 学习仓库：示例代码按《尚硅谷大模型技术之 Python（V3.0）》的 14 章目录逐章重新编写，`examples/chXX_<主题>/` 与教材章节一一对应（ch02–ch14；第 1 章为理论无代码）。所有示例只依赖标准库，需可独立运行。`README.md` 有章节对照表，`docs/study-guide.md` 是学习打卡表。

## 常用命令

```bash
# 运行单个示例（仓库根目录执行）
py examples/ch02_getting_started/hello.py

# 运行全部示例（交互式示例自动喂入预设输入）
py scripts/run_examples.py
py scripts/run_examples.py --chapter ch04        # 只跑某一章
py scripts/run_examples.py --non-interactive    # 跳过交互式示例
py scripts/run_examples.py --list               # 列出示例
py scripts/run_examples.py -v                   # 打印完整输出

# 测试（unittest 无需额外依赖）
py -m unittest discover -s tests -v
py -m unittest discover -s tests -p "test_code_behaviors.py" -v   # 只跑行为测试
py -m unittest tests.test_code_behaviors.TestCh04FlowControl -v   # 单个测试类
py -m unittest tests.test_code_behaviors.TestCh04FlowControl.test_quiz_game -v  # 单个测试

# 开发依赖装在本地 .venv（已 gitignore）：pytest / ruff
.venv/Scripts/python.exe -m pytest -q
.venv/Scripts/python.exe -m ruff check .
.venv/Scripts/python.exe -m ruff check . --fix
```

## 关键设计（改代码前需要知道的）

- **示例脚本结构**：每个文件以模块 docstring 开头（章节、主题、运行命令），纯函数放模块级，演示逻辑放 `main()` 并由 `if __name__ == "__main__":` 保护——测试会通过 importlib 按路径加载这些模块，顶层不能有副作用。
- **文件名以两位数字开头**（`01_xxx.py`），无法用普通 `import` 语句导入，测试统一用 `tests/test_code_behaviors.py` 里的 `load_example()` 按文件路径加载。
- **交互式示例的预设输入只有一份**：`scripts/run_examples.py` 的 `INTERACTIVE_INPUTS`（相对路径 -> stdin 文本），`scripts/run_examples.py` 和 `tests/test_examples_smoke.py` 共用。用 `input()` 的新示例必须登记到这里，否则冒烟测试会 EOFError。需要可测试性的交互示例把 `input_fn` / `print_fn` 做成可注入参数（见 `ch04_flow_control/05_quiz_game.py`、`ch05_functions/05_fitness_challenge.py`、`ch06_containers/07_score_stats.py`）。
- **`discover_examples()` 的排除规则**：跳过 `__init__.py`、`examples/ch10_modules_packages/greeting.py` 和 `order_app/` 包内部文件（它们是被 import 的模块/包，不是示例入口，见 `NON_ENTRY_FILES` / `NON_ENTRY_PREFIXES`）。新增同类“被导入模块”时同步更新。
- **Windows 兼容**：
  - 第 13 章多进程示例必须用 spawn 安全写法（进程任务为模块级函数、`main()` 在 `__main__` 保护下），`multiprocessing` 的 Value/Lock/Queue 通过 `Process(args=...)` 传递。
  - 示例的 `print` 输出不用 emoji（Windows 控制台/管道默认 GBK 会 UnicodeEncodeError）；`run_examples.py` 和冒烟测试给子进程设置 `PYTHONUTF8=1`、`PYTHONUNBUFFERED=1`。
  - 文件读写示例一律显式 `encoding="utf-8"`；需要路径时用 `Path(__file__).resolve().parent` 计算，避免依赖 cwd。
- **写文件类示例不落盘到仓库**：写入/目录/复制等演示全部在 `tempfile.TemporaryDirectory()` 里进行；只读示例使用 `examples/ch12_file_io/data/sample.txt`。
- **包示例**：`examples/ch10_modules_packages/order_app/`（含子包 `pay/`）用相对导入和 `__all__` 演示 `__init__.py` 的作用；该目录下的脚本依赖 `sys.path[0]` 为脚本所在目录，直接按脚本运行即可。
- **ruff 配置**（`pyproject.toml`）：line-length 100，规则 `E/F/W/I/UP/B`。`ignore` 里的 `UP031/UP032/B033/B905/B018` 是教学示例有意保留的写法（`%`/`format` 格式化、集合字面量去重演示、不带 `strict` 的 `zip`、为演示异常写的“无用表达式”），不要改示例去迎合这些规则。需要时用行内 `# noqa: <rule>` 并说明原因。

## 新增/修改示例时的约定

1. 文件命名 `NN_english_topic.py`，放在对应章节目录；新章节目录需加 `__init__.py`。
2. 顶部 docstring 写明章节、主题和运行方式；类型注解与 `pyproject.toml` 的 `requires-python = ">=3.10"` 兼容。
3. 若为交互式：在 `scripts/run_examples.py` 的 `INTERACTIVE_INPUTS` 登记预设输入，并在 README 的「交互式示例」表格补一行。
4. 在 README「章节与示例对照表」和 `docs/study-guide.md` 中补充对应条目。
5. 涉及核心逻辑的纯函数，在 `tests/test_code_behaviors.py` 加断言；跑 `py scripts/run_examples.py`、`unittest`、`ruff check .` 确认全绿。
6. 冒烟测试断言示例总数 `>= 50`（现为 55），删改示例数量时注意该断言。
