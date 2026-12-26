"""行为测试：挑选各章示例中的核心函数，验证它们的输出符合预期。

示例文件名以数字开头（如 01_branches.py），不能直接用 import 语句导入，
因此这里用 importlib 按文件路径加载模块。
"""

from __future__ import annotations

import importlib.util
import math
import tempfile
import unittest
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]


def load_example(relative_path: str, name: str | None = None) -> ModuleType:
    """按文件路径加载 examples 下的示例模块。"""
    path = ROOT / relative_path
    module_name = name or "ex_" + path.stem
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载示例：{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestCh04FlowControl(unittest.TestCase):
    def setUp(self) -> None:
        self.branches = load_example("examples/ch04_flow_control/01_branches.py")
        self.table = load_example("examples/ch04_flow_control/03_multiplication_table.py")
        self.quiz = load_example("examples/ch04_flow_control/05_quiz_game.py")

    def test_life_stage_and_grade(self) -> None:
        self.assertEqual(self.branches.life_stage(8), "幼儿")
        self.assertEqual(self.branches.life_stage(18), "青少年")
        self.assertEqual(self.branches.life_stage(70), "老年")
        self.assertEqual(self.branches.grade(95), "优秀")
        self.assertEqual(self.branches.grade(65), "及格")
        self.assertEqual(self.branches.grade(40), "不及格")
        self.assertEqual(self.branches.grade(120), "分数不合法")

    def test_multiplication_table(self) -> None:
        lines = self.table.multiplication_table(3).splitlines()
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0], "1*1=1 ")
        self.assertEqual(lines[1].split(), ["1*2=2", "2*2=4"])
        self.assertEqual(lines[2].split(), ["1*3=3", "2*3=6", "3*3=9"])
        self.assertEqual(len(self.table.multiplication_table().splitlines()), 9)

    def test_quiz_game(self) -> None:
        answers = iter(["x", "a", "b"])
        silent = lambda *args, **kwargs: None  # noqa: E731
        passed = self.quiz.play(
            quiz=[("Q1", "a"), ("Q2", "b")],
            max_tries=2,
            input_fn=lambda prompt="": next(answers),
            print_fn=silent,
        )
        self.assertTrue(passed)

        # 三次都答错 → 挑战失败
        wrong = iter(["x", "y", "z"])
        failed = self.quiz.play(
            quiz=[("Q1", "a")],
            max_tries=3,
            input_fn=lambda prompt="": next(wrong),
            print_fn=silent,
        )
        self.assertFalse(failed)

        # 输入 q 退出
        quit_input = iter(["q"])
        quit_result = self.quiz.play(
            quiz=[("Q1", "a")],
            input_fn=lambda prompt="": next(quit_input),
            print_fn=silent,
        )
        self.assertFalse(quit_result)


class TestCh05Functions(unittest.TestCase):
    def test_recursion(self) -> None:
        recursion = load_example("examples/ch05_functions/04_recursion.py")
        self.assertEqual(recursion.factorial(0), 1)
        self.assertEqual(recursion.factorial(6), 720)
        self.assertEqual(recursion.factorial_iterative(6), 720)
        self.assertEqual([recursion.fibonacci(i) for i in range(1, 8)], [1, 1, 2, 3, 5, 8, 13])

    def test_fitness_challenge(self) -> None:
        fitness = load_example("examples/ch05_functions/05_fitness_challenge.py")
        self.assertEqual(fitness.calc_total(30, 25, 20), 75)
        self.assertEqual(fitness.calc_total(), 0)
        self.assertAlmostEqual(fitness.calc_avg(75, 3), 25.0)
        self.assertAlmostEqual(fitness.calc_avg(70), 10.0)
        self.assertIn("成功", fitness.check_success(75, 40))
        self.assertIn("失败", fitness.check_success(75, 120))


class TestCh06Containers(unittest.TestCase):
    def test_slice(self) -> None:
        slicing = load_example("examples/ch06_containers/04_slice.py")
        self.assertEqual(slicing.reverse_text("Python"), "nohtyP")
        self.assertTrue(slicing.is_palindrome("level"))
        self.assertFalse(slicing.is_palindrome("hello"))

    def test_score_stats(self) -> None:
        stats = load_example("examples/ch06_containers/07_score_stats.py")
        result = stats.summarize([88, 95, 56, 72, 95])
        self.assertEqual(result["人数"], 5)
        self.assertEqual(result["最高分"], 95)
        self.assertEqual(result["最低分"], 56)
        self.assertEqual(result["平均分"], 81.2)
        self.assertEqual(result["及格人数"], 4)
        self.assertEqual(result["优秀人数"], 2)


class TestCh07Oop(unittest.TestCase):
    def test_abstract_class(self) -> None:
        shapes = load_example("examples/ch07_oop/05_abstract_class.py")
        circle = shapes.Circle(3)
        self.assertAlmostEqual(circle.area(), math.pi * 9)
        self.assertAlmostEqual(circle.perimeter(), 2 * math.pi * 3)
        with self.assertRaises(TypeError):
            shapes.Shape()  # type: ignore[abstract]
        with self.assertRaises(TypeError):
            shapes.BadShape()  # type: ignore[abstract]

    def test_encapsulation_and_magic_methods(self) -> None:
        oop = load_example("examples/ch07_oop/04_encapsulation_magic_methods.py")
        account = oop.BankAccount("张三", 100, "123456")
        account.deposit(50)
        account.withdraw(30)
        self.assertEqual(account.balance, 120)
        with self.assertRaises(ValueError):
            account.withdraw(1000)
        with self.assertRaises(ValueError):
            account.balance = -1

        v = oop.Vector(1, 2) + oop.Vector(3, 4)
        self.assertEqual((v.x, v.y), (4, 6))
        self.assertEqual(v, oop.Vector(4, 6))
        self.assertEqual(str(v), "(4, 6)")
        self.assertEqual(len(oop.Playlist(["a", "b"])), 2)


class TestCh08FunctionAdvanced(unittest.TestCase):
    def test_closures(self) -> None:
        closures = load_example("examples/ch08_function_advanced/05_closures.py")
        counter = closures.make_counter()
        self.assertEqual([counter(), counter(), counter()], [1, 2, 3])
        other = closures.make_counter(10)
        self.assertEqual(other(), 11)
        self.assertEqual(closures.make_adder(5)(10), 15)
        self.assertEqual(closures.make_multiplier(3)(7), 21)

    def test_decorators(self) -> None:
        decorators = load_example("examples/ch08_function_advanced/06_decorators.py")
        calls: list[int] = []

        @decorators.log_call
        def ping(x: int) -> int:
            calls.append(x)
            return x * 2

        self.assertEqual(ping(21), 42)
        self.assertEqual(calls, [21])
        self.assertEqual(ping.__name__, "ping")

        @decorators.repeat(3)
        def append_once() -> int:
            calls.append(0)
            return len(calls)

        # repeat(3) 会让函数连续执行 3 次；calls 原有 1 个元素（ping 留下的 [21]）
        self.assertEqual(append_once(), 4)
        self.assertEqual(len(calls), 1 + 3)


class TestCh09Exceptions(unittest.TestCase):
    def test_custom_exception(self) -> None:
        exc_mod = load_example("examples/ch09_exceptions/03_custom_exception.py")
        account = exc_mod.BankAccount("张三", 50)
        with self.assertRaises(exc_mod.InsufficientBalanceError) as ctx:
            account.withdraw(100)
        self.assertEqual(ctx.exception.balance, 50)
        self.assertEqual(ctx.exception.amount, 100)
        with self.assertRaises(ValueError):
            account.withdraw(-10)
        self.assertTrue(issubclass(exc_mod.InvalidAmountError, ValueError))
        self.assertEqual(account.withdraw(20), 30)


class TestCh10Packages(unittest.TestCase):
    def test_order_package_directly(self) -> None:
        """不通过子进程，也能验证 order_app 包内部逻辑。"""
        import sys

        pkg_dir = ROOT / "examples" / "ch10_modules_packages"
        if str(pkg_dir) not in sys.path:
            sys.path.insert(0, str(pkg_dir))
        from order_app.pay.wechat import pay_timeout

        order_mod = load_example("examples/ch10_modules_packages/order_app/order.py")
        order = order_mod.create_order("键盘", 199)
        self.assertEqual(order["status"], "待支付")
        order_mod.close_order(order)
        self.assertEqual(order["status"], "已关闭")
        self.assertEqual(pay_timeout, 30)
        with self.assertRaises(ValueError):
            order_mod.create_order("太贵的电脑", order_mod.max_order_amount + 1)


class TestCh11IteratorsGenerators(unittest.TestCase):
    def test_iterator_and_generator(self) -> None:
        iter_mod = load_example("examples/ch11_iterators_generators/01_iterators.py")
        self.assertEqual(list(iter_mod.Countdown(3)), [3, 2, 1])
        it = iter(iter_mod.Countdown(2))
        self.assertEqual([next(it), next(it)], [2, 1])
        with self.assertRaises(StopIteration):
            next(it)

        gen_mod = load_example("examples/ch11_iterators_generators/02_generators.py")
        self.assertEqual(list(gen_mod.countdown(3)), [3, 2, 1])
        self.assertEqual(list(gen_mod.fibonacci(8)), [1, 1, 2, 3, 5, 8, 13, 21])
        counter = gen_mod.infinite_counter(5)
        self.assertEqual([next(counter) for _ in range(3)], [5, 6, 7])


class TestCh12FileIo(unittest.TestCase):
    def test_register_and_login(self) -> None:
        practice = load_example("examples/ch12_file_io/04_practice.py")
        with tempfile.TemporaryDirectory() as tmp:
            users_file = Path(tmp) / "users.txt"
            self.assertIn("注册成功", practice.register(users_file, "张三", "123456"))
            self.assertIn("已存在", practice.register(users_file, "张三", "654321"))
            self.assertIn("至少 6 位", practice.register(users_file, "李四", "abc"))
            self.assertIn("注册成功", practice.register(users_file, "李四", "abc123"))
            self.assertEqual(
                practice.load_users(users_file), {"张三": "123456", "李四": "abc123"}
            )
            self.assertIn("登录成功", practice.login(users_file, "张三", "123456"))
            self.assertIn("密码错误", practice.login(users_file, "张三", "000000"))
            self.assertIn("不存在", practice.login(users_file, "王五", "123456"))


if __name__ == "__main__":
    unittest.main()
