"""第 10 章：包的导入方式（包 = 含 __init__.py 的目录，里面可以放模块和子包）。

运行：py examples/ch10_modules_packages/02_package_import.py
"""

# 方式 9：import 包名 —— 只执行包的 __init__.py，通过「包名.内容」访问
import order_app

# 方式 1：import 包名.模块名
import order_app.order

# 方式 2：import 包名.模块名 as 别名
import order_app.order as order_mod

# 方式 8：from 包名 import * —— 导入 order_app/__init__.py 中 __all__ 列出的名字
from order_app import *  # noqa: F403

# 方式 6/7：from 包名 import 模块名 [as 别名]
from order_app import order, pay

# 方式 3/4：from 包名.模块名 import 具体内容 [as 别名]
from order_app.order import close_order
from order_app.order import create_order as new_order
from order_app.pay import alipay, wechat
from order_app.pay.wechat import pay as wechat_pay


def main() -> None:
    print("包的位置：", order_app.__file__)
    print("order_app.__all__：", order_app.__all__)
    print("pay.__all__：", pay.__all__)

    # 方式 1：import 包名.模块名
    print(order_app.order.max_order_amount)
    print(order_app.order.tip("通过完整路径调用"))

    # 方式 2：别名
    order1 = order_mod.create_order("机械键盘", 599)
    print(order1)

    # 方式 3/4
    close_order(order1)
    print("关闭后：", order1)
    order2 = new_order("显示器", 1999)
    print(order2)

    # 方式 6/7
    print(wechat.tip())
    print(wechat_pay(order2))
    print("支付宝超时时间：", alipay.pay_timeout)
    print(alipay.pay(order2))
    print("order 模块：", order.create_order("鼠标", 99))

    # 方式 8：__init__.py 里导入的名字可以直接使用
    order3 = create_order("耳机", 299)  # noqa: F405
    print(order3, pay.wechat.tip())


if __name__ == "__main__":
    main()
