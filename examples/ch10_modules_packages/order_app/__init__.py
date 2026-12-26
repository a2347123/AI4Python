"""订单应用包：演示包（package）与 __init__.py 的用法。

包的目录结构：
    order_app/
        __init__.py      <- 包的入口，导入包时自动执行
        order.py         <- 订单模块
        pay/             <- 子包
            __init__.py
            wechat.py
            alipay.py

__init__.py 里可以做两件事：
1. 导入子模块/子包，方便使用者用「from order_app import ...」直接拿到常用内容；
2. 定义 __all__，控制「from order_app import *」时导出哪些名字。
"""

from . import pay
from .order import close_order, create_order, max_order_amount

__all__ = ["create_order", "close_order", "max_order_amount", "order", "pay"]
