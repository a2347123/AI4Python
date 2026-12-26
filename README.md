# AI4Python

跟随《尚硅谷大模型技术之 Python（V3.0）》逐章整理的可运行示例代码与学习笔记。

- **按章节组织**：目录编号与教材章节一一对应（`ch02` ~ `ch14`），共 55 个可独立运行的示例脚本
- **零第三方依赖**：示例代码只使用 Python 标准库，安装好 Python 就能跑
- **交互式示例可测试**：答题闯关、成绩统计等输入型示例都带预设输入，可被自动运行
- **自带测试与检查**：冒烟测试保证每个示例都能正常运行，行为测试验证核心函数输出

## 目录结构

```text
AI4Python/
├── README.md                       # 项目说明（本文件）
├── docs/
│   └── study-guide.md              # 学习路线与章节打卡表
├── examples/                       # 按章节组织的示例代码
│   ├── ch02_getting_started/       # 第 2 章 初识 Python
│   ├── ch03_core_basics/           # 第 3 章 Python 核心基础
│   ├── ch04_flow_control/          # 第 4 章 流程控制语句
│   ├── ch05_functions/             # 第 5 章 函数入门
│   ├── ch06_containers/            # 第 6 章 数据容器
│   ├── ch07_oop/                   # 第 7 章 面向对象
│   ├── ch08_function_advanced/     # 第 8 章 函数进阶
│   ├── ch09_exceptions/            # 第 9 章 错误与异常
│   ├── ch10_modules_packages/      # 第 10 章 模块与包（含示例模块 greeting.py 与包 order_app/）
│   ├── ch11_iterators_generators/  # 第 11 章 迭代器 vs 生成器
│   ├── ch12_file_io/               # 第 12 章 文件操作（含示例数据 data/sample.txt）
│   ├── ch13_concurrency/           # 第 13 章 进程与线程
│   └── ch14_coroutine/             # 第 14 章 协程
├── scripts/
│   └── run_examples.py             # 一键运行全部示例
├── tests/
│   ├── test_examples_smoke.py      # 冒烟测试：所有示例都能正常运行
│   └── test_code_behaviors.py      # 行为测试：核心函数输出符合预期
├── .editorconfig                   # 编辑器统一格式（UTF-8、LF、4 空格）
├── .gitattributes                  # 统一换行符
├── .gitignore                      # Python 常用忽略规则
├── pyproject.toml                  # 项目元数据 + ruff / pytest 配置
└── requirements-dev.txt            # 开发依赖（pytest、ruff）
```

## 环境要求与快速开始

需要 Python **3.10 及以上**（本仓库在 Python 3.14 上验证通过）。

```bash
# 1. 确认 Python 版本
py --version            # Linux / macOS 用 python3 --version

# 2. （可选）创建并激活虚拟环境
py -m venv .venv
source .venv/Scripts/activate     # Git Bash
# .venv\Scripts\Activate.ps1      # PowerShell
# .venv\Scripts\activate.bat      # CMD

# 3. 安装开发依赖（只有跑测试、代码检查时需要；示例本身只用标准库）
py -m pip install -r requirements-dev.txt
```

## 运行示例

```bash
# 运行单个示例（在仓库根目录执行）
py examples/ch02_getting_started/hello.py

# 运行全部示例（交互式示例会自动喂入预设输入），并汇总结果
py scripts/run_examples.py

# 常用参数
py scripts/run_examples.py --chapter ch04     # 只运行第 4 章
py scripts/run_examples.py --non-interactive  # 跳过需要键盘输入的示例
py scripts/run_examples.py --list             # 只列出所有示例
py scripts/run_examples.py --verbose          # 打印每个示例的完整输出
```

> Windows 下如果直接用 `> out.txt` 重定向输出，控制台默认 GBK 编码可能导致中文报错，
> 可先执行 `set PYTHONUTF8=1`（CMD）或 `export PYTHONUTF8=1`（Git Bash）。
> 使用 `py scripts/run_examples.py` 时脚本已自动设置好。

### 交互式示例

下面 4 个示例运行后会等待键盘输入，直接运行时按提示输入即可；
自动化运行（`run_examples.py` / 测试）时使用 `scripts/run_examples.py` 中 `INTERACTIVE_INPUTS` 里的预设输入。

| 示例 | 说明 |
| --- | --- |
| `examples/ch03_core_basics/06_input_demo.py` | `input()` 获取输入并做类型转换 |
| `examples/ch04_flow_control/05_quiz_game.py` | 综合案例：答题闯关挑战赛 |
| `examples/ch05_functions/05_fitness_challenge.py` | 综合案例：健身打卡挑战赛 |
| `examples/ch06_containers/07_score_stats.py` | 成绩录入与统计 |

## 运行测试与代码检查

```bash
# 标准库 unittest（无需安装任何依赖）
py -m unittest discover -s tests -v

# 安装开发依赖后也可以用 pytest / ruff
pytest
ruff check .
```

- `tests/test_examples_smoke.py`：逐个运行 `examples/` 下全部示例，确认退出码为 0（约 30~60 秒）
- `tests/test_code_behaviors.py`：加载各章示例中的核心函数（如 `factorial`、`grade`、`multiplication_table`、`make_counter` 等），验证返回值符合预期

## 章节与示例对照表

| 章节 | 主题 | 示例目录 | 示例文件 |
| --- | --- | --- | --- |
| 第 1 章 | 必备基础知识 | — | 理论内容，无代码（见 `docs/study-guide.md`） |
| 第 2 章 | 初识 Python | `examples/ch02_getting_started/` | `hello.py`：第一个程序、print 参数、注释 |
| 第 3 章 | Python 核心基础 | `examples/ch03_core_basics/` | `01_literals_variables.py` 字面量/变量/常量/命名规则<br>`02_data_types.py` 数据类型、转义字符、格式化输出<br>`03_type_conversion.py` 类型转换<br>`04_operators.py` 各类运算符与优先级<br>`05_number_systems.py` 进制转换<br>`06_input_demo.py` input()（交互式） |
| 第 4 章 | 流程控制语句 | `examples/ch04_flow_control/` | `01_branches.py` 分支与嵌套分支<br>`02_loops.py` while / for / 嵌套循环<br>`03_multiplication_table.py` 九九乘法表<br>`04_break_continue.py` break / continue / for-else<br>`05_quiz_game.py` 综合案例：答题闯关（交互式） |
| 第 5 章 | 函数入门 | `examples/ch05_functions/` | `01_function_basics.py` 定义、调用、返回值、文档字符串<br>`02_parameters.py` 位置/关键字/默认值/可变参数/解包<br>`03_scope.py` 全局与局部作用域、global<br>`04_recursion.py` 嵌套调用与递归<br>`05_fitness_challenge.py` 综合案例：健身挑战（交互式） |
| 第 6 章 | 数据容器 | `examples/ch06_containers/` | `01_list.py` 列表<br>`02_tuple.py` 元组<br>`03_string.py` 字符串方法<br>`04_slice.py` 切片<br>`05_set.py` 集合<br>`06_dict.py` 字典<br>`07_score_stats.py` 成绩统计小练习（交互式） |
| 第 7 章 | 面向对象 | `examples/ch07_oop/` | `01_class_basics.py` 类与实例化<br>`02_attributes_methods.py` 实例/类属性、实例/类/静态方法<br>`03_inheritance_polymorphism.py` 继承、重写、多重继承、多态<br>`04_encapsulation_magic_methods.py` 权限控制、property、魔法方法<br>`05_abstract_class.py` 抽象类 |
| 第 8 章 | 函数进阶 | `examples/ch08_function_advanced/` | `01_functions_as_objects.py` 函数是对象、高阶函数、条件表达式<br>`02_map_filter_sorted_reduce.py` lambda 与数据处理函数<br>`03_comprehensions.py` 列表/字典/集合推导式、生成器表达式<br>`04_copy_and_scope.py` 浅拷贝/深拷贝、LEGB 作用域<br>`05_closures.py` 闭包<br>`06_decorators.py` 函数装饰器、带参装饰器、类装饰器<br>`07_type_hints.py` 类型注解 |
| 第 9 章 | 错误与异常 | `examples/ch09_exceptions/` | `01_common_exceptions.py` 常见内置异常<br>`02_try_except.py` try/except/else/finally、raise、异常传递<br>`03_custom_exception.py` 自定义异常类 |
| 第 10 章 | 模块与包 | `examples/ch10_modules_packages/` | `01_module_import.py` 模块的 5 种导入方式<br>`02_package_import.py` 包的导入方式与 `__init__.py`<br>`03_stdlib_tour.py` 标准库巡礼（sys/math/random/time/datetime/copy/os）<br>配套：`greeting.py`（示例模块）、`order_app/`（示例包与子包 `pay/`） |
| 第 11 章 | 迭代器 vs 生成器 | `examples/ch11_iterators_generators/` | `01_iterators.py` 可迭代对象、迭代器、自定义迭代器<br>`02_generators.py` yield、生成器、生成器表达式 |
| 第 12 章 | 文件操作 | `examples/ch12_file_io/` | `01_read_file.py` read/readline/for 遍历/readlines、with<br>`02_write_file.py` w/x/a/r+/w+/a+、flush<br>`03_directory_ops.py` os / os.path / pathlib 目录操作<br>`04_practice.py` 小练习：复制文件目录、注册登录<br>配套：`data/sample.txt` |
| 第 13 章 | 进程与线程 | `examples/ch13_concurrency/` | `01_process_basics.py` Process 创建、join/terminate/daemon、继承 Process<br>`02_process_communication.py` 不共享变量、Lock、Queue、Pipe<br>`03_process_pool.py` ProcessPoolExecutor<br>`04_thread_basics.py` Thread、Lock/RLock、继承 Thread、售票案例<br>`05_thread_pool_and_gil.py` ThreadPoolExecutor、GIL、多进程 vs 多线程 |
| 第 14 章 | 协程 | `examples/ch14_coroutine/` | `01_asyncio_basics.py` async/await、gather、create_task、超时<br>`02_async_practice.py` 综合案例：并发模拟下载 |

## 项目约定

- **代码风格**：遵循 PEP 8，行宽 100，4 空格缩进；配置见 `pyproject.toml` 的 `[tool.ruff]`（规则 `E/F/W/I/UP/B`）
- **文件头**：每个示例以模块 docstring 开头，写明章节、主题与运行方式
- **入口保护**：示例的演示逻辑写在 `main()` 中，并用 `if __name__ == "__main__":` 保护，方便被测试 import
- **命名**：示例文件用 `两位数字_英文小写_下划线.py` 命名，按学习顺序排列
- **编码与换行**：UTF-8 无 BOM，LF 换行（见 `.editorconfig`、`.gitattributes`）
- **交互式示例**：预设输入统一维护在 `scripts/run_examples.py` 的 `INTERACTIVE_INPUTS` 中，测试复用同一份映射
- **不提交的内容**：虚拟环境、`__pycache__`、测试/检查缓存、IDE 配置等见 `.gitignore`

## 学习建议

1. 按章节顺序打开示例文件，先读注释再运行，观察输出结果
2. 动手改一改代码（改参数、改条件、故意写错看看报错），再恢复原样
3. 每学完一章，在 [docs/study-guide.md](docs/study-guide.md) 里勾选对应知识点
4. 完成章节后尝试独立实现示例中的「小练习 / 综合案例」，再对照参考实现

## 参考资料

- 学习资料：《尚硅谷大模型技术之 Python（V3.0）》
  <https://github.com/a2347123/fPDF/blob/main/Python/%E5%B0%9A%E7%A1%85%E8%B0%B7%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8A%80%E6%9C%AF%E4%B9%8B%2BPython%EF%BC%88V3.0).docx>
- 本仓库示例代码依据该资料的章节目录与知识点重新编写整理，用于个人学习练习。
