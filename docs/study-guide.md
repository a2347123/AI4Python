# 学习路线与打卡表

> 对应《尚硅谷大模型技术之 Python（V3.0）》目录整理。
> 每学完一个知识点就把 `[ ]` 改成 `[x]`；示例文件都可以直接运行（在仓库根目录执行 `py <文件路径>`）。

## 第 1 章 必备基础知识（理论，无代码）

- [ ] 计算机组成：硬件（运算器、控制器、存储器、输入设备、输出设备）与软件
- [ ] 计算机语言、代码、程序的概念
- [ ] 计算机语言简史：机器语言 → 汇编语言 → 高级语言
- [ ] 编译型语言 vs 解释型语言（Python 是解释型）

## 第 2 章 初识 Python

- [ ] Python 的特点与在 AI 领域的应用
- [ ] 安装 Python 解释器、PyCharm，熟悉常用设置
- [ ] 三种运行方式：命令行模式、脚本模式、IDE 模式
- [ ] 示例：`examples/ch02_getting_started/hello.py`

## 第 3 章 Python 核心基础

- [ ] 字面量、变量、常量（全大写约定）
- [ ] 标识符命名规则与常见命名风格
- [ ] 单行注释、多行注释、文件编码注释
- [ ] 字符编码：utf-8 等
- [ ] 数据类型：int、float、str、bool、NoneType，`type()` 查看类型
- [ ] 字符串四种定义方式、格式化输出（`%`、`f-string`）、转义字符
- [ ] 数据类型转换：`int()`、`float()`、`str()`、`bool()`、隐式转换
- [ ] 运算符：算术、赋值、比较、逻辑（短路与返回值）、成员、身份、优先级
- [ ] 进制：`0b` / `0o` / `0x` 与 `bin()` / `oct()` / `hex()` / `int(x, base)`
- [ ] 输入语句 `input()`（返回字符串）
- [ ] 示例：`examples/ch03_core_basics/01_literals_variables.py` ~ `06_input_demo.py`

## 第 4 章 流程控制语句

- [ ] 单分支、双分支、多分支、嵌套分支
- [ ] while 循环、for 循环、对比与嵌套循环
- [ ] 九九乘法表案例
- [ ] `continue` 与 `break`（以及 `for ... else`）
- [ ] 综合案例：答题闯关挑战赛
- [ ] 示例：`examples/ch04_flow_control/01_branches.py` ~ `05_quiz_game.py`

## 第 5 章 函数入门

- [ ] 函数的概念与分类、定义与调用
- [ ] 位置参数、关键字参数、`/` 与 `*` 限制传参方式
- [ ] 参数默认值、可变参数 `*args` / `**kwargs`
- [ ] 特殊字面量 `None`
- [ ] 返回值与 `return`
- [ ] 全局作用域 / 局部作用域、`global` 关键字
- [ ] 嵌套调用、递归调用
- [ ] 函数说明文档（docstring）
- [ ] 综合案例：健身打卡挑战赛
- [ ] 示例：`examples/ch05_functions/01_function_basics.py` ~ `05_fitness_challenge.py`

## 第 6 章 数据容器

- [ ] 列表：定义、下标、增删改查、常用方法、内置函数、循环遍历
- [ ] 元组：定义、不可修改、常用方法、解包、与列表对比
- [ ] 字符串：特点、常用方法、内置函数、遍历
- [ ] 序列的切片操作：`序列[起始:结束:步长]`
- [ ] 集合：定义、增删、数学运算（并/交/差/对称差）
- [ ] 字典：定义、增删改查、常用方法、遍历
- [ ] 数据容器通用操作与特点对比
- [ ] 小练习：成绩录入与统计
- [ ] 示例：`examples/ch06_containers/01_list.py` ~ `07_score_stats.py`

## 第 7 章 面向对象

- [ ] 对象、类、实例与实例化
- [ ] 类的定义、`__init__`、实例属性、实例方法、`self`
- [ ] 实例属性 vs 类属性
- [ ] 实例方法、类方法（`@classmethod`）、静态方法（`@staticmethod`）
- [ ] 继承、方法重写、`super()`、`isinstance()` / `issubclass()`、多重继承与 MRO
- [ ] 权限控制：公开属性、`_protected`、`__private`、getter/setter、`property`
- [ ] 魔法方法：`__str__`、`__repr__`、`__add__`、`__eq__`、`__len__`、`__getitem__` 等
- [ ] `object` 类与多态（标准多态、鸭子多态）
- [ ] 抽象类：`abc.ABC` 与 `@abstractmethod`
- [ ] 示例：`examples/ch07_oop/01_class_basics.py` ~ `05_abstract_class.py`

## 第 8 章 函数进阶

- [ ] 重新认识函数：函数也是对象
- [ ] 函数多返回值、参数打包与解包
- [ ] 高阶函数、条件表达式、匿名函数 `lambda`
- [ ] 数据处理函数：`map`、`filter`、`sorted`、`reduce`
- [ ] 列表推导式（以及字典/集合推导式、生成器表达式）
- [ ] 常用内置函数梳理
- [ ] 浅拷贝 vs 深拷贝（直接赋值、`copy.copy`、`copy.deepcopy`）
- [ ] 四种作用域 LEGB 与 `nonlocal` / `global`
- [ ] 闭包：基本形式、保存外层变量的机制、优缺点
- [ ] 装饰器：函数装饰器、带参装饰器、类装饰器、多个装饰器叠加
- [ ] 变量类型注解、函数类型注解
- [ ] 示例：`examples/ch08_function_advanced/01_functions_as_objects.py` ~ `07_type_hints.py`

## 第 9 章 错误与异常

- [ ] 错误 vs 异常，常见内置异常类型
- [ ] 异常处理：`try` / `except` / `else` / `finally`
- [ ] 捕获指定异常、多个 `except`、一个 `except` 捕获多种异常、获取异常信息
- [ ] 手动抛出异常 `raise`（含 `raise ... from ...`）
- [ ] 异常的传递机制
- [ ] 自定义异常类
- [ ] 示例：`examples/ch09_exceptions/01_common_exceptions.py` ~ `03_custom_exception.py`

## 第 10 章 模块与包

- [ ] 模块的概念、分类、创建
- [ ] 5 种导入模块的方式（`import`、`as`、`from ... import ...`、`*`）
- [ ] `__all__` 与 `__name__`（`if __name__ == "__main__"`）
- [ ] 标准库模块（sys、math、random、time、datetime、copy、os 等）
- [ ] 包与模块的关系、创建包、`__init__.py` 的作用
- [ ] 9 种导入包的方式与子包 `pay/`
- [ ] 第三方包与 pip 常用命令、全局环境 vs 虚拟环境
- [ ] 示例：`examples/ch10_modules_packages/01_module_import.py` ~ `03_stdlib_tour.py`

## 第 11 章 迭代器 vs 生成器

- [ ] 可迭代对象（`__iter__`）与迭代器（`__iter__` + `__next__`）
- [ ] `iter()` / `next()` / `StopIteration`，for 循环背后的逻辑
- [ ] 自定义迭代器、迭代器的优势（按需计算、省内存）
- [ ] 生成器函数 `yield`、生成器对象、生成器表达式
- [ ] 示例：`examples/ch11_iterators_generators/01_iterators.py`、`02_generators.py`

## 第 12 章 文件操作

- [ ] 纯文本文件 vs 二进制文件；绝对路径 vs 相对路径
- [ ] 操作文件的标准流程：打开 → 读写 → 关闭
- [ ] 读取：`read`、`readline`、`for` 遍历、`readlines`、最佳实践
- [ ] `with` 上下文管理器（自动关闭文件）
- [ ] 写入：`w`、`x`、`a` 模式，`flush`
- [ ] 组合模式：`r+`、`w+`、`x+`、`a+`
- [ ] 目录操作：`os.mkdir`、`os.makedirs`、`os.rmdir`、`os.removedirs`、`os.path.*`、`os.scandir`、`os.walk`
- [ ] 小练习：复制文件/目录、注册与登录
- [ ] 示例：`examples/ch12_file_io/01_read_file.py` ~ `04_practice.py`

## 第 13 章 进程与线程

- [ ] 并发 vs 并行、同步 vs 异步、进程 vs 线程
- [ ] 主进程与子进程、`Process` 创建进程及参数
- [ ] 进程控制：`Lock`、`join`、`terminate`、守护进程 daemon
- [ ] 进程之间不共享变量；`Queue`、`Pipe` 进程通信
- [ ] 继承 `Process` 创建进程、`ProcessPoolExecutor` 进程池
- [ ] `Thread` 创建线程、继承 `Thread`、线程锁 Lock / RLock
- [ ] 线程池 `ThreadPoolExecutor`
- [ ] GIL 全局解释器锁；多进程 vs 多线程如何选择
- [ ] 示例：`examples/ch13_concurrency/01_process_basics.py` ~ `05_thread_pool_and_gil.py`

## 第 14 章 协程

- [ ] 什么是协程
- [ ] 协程函数（`async def`）vs 协程对象
- [ ] `await` 关键字
- [ ] 多个任务同步执行 vs 异步执行
- [ ] `asyncio.gather`、`asyncio.create_task`、超时控制
- [ ] 综合案例：并发模拟下载图片
- [ ] 示例：`examples/ch14_coroutine/01_asyncio_basics.py`、`02_async_practice.py`
- [ ] 图解（`docs/diagrams/`）：
  - `ch14_coroutine_vs_function.svg` —— 协程 vs 普通函数：能在 `await` 处暂停/继续
  - `ch14_event_loop_await_cycle.svg` —— 事件循环内部：一个 `await` 从暂停到被唤醒（就绪队列 + 定时器），以及漏写 `await` 的区别
  - `ch14_event_loop_schedule.svg` —— 事件循环调度多个任务的时间线（`asyncio.gather`）
- [ ] 动画 PPT：`docs/slides/ch14_thread_coroutine_cpu_eventloop.pptx` —— 线程 / 协程 / CPU / 事件循环如何配合（放映后在第 3、4 页点击逐步播放）
