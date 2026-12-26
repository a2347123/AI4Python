"""订单模块：创建订单、关闭订单。"""

# 订单最大金额
max_order_amount = 5000

_next_order_id = 1001


def create_order(goods: str, amount: float) -> dict[str, object]:
    """创建订单，返回订单字典。金额不合法时抛出 ValueError。"""
    global _next_order_id
    if not 0 < amount <= max_order_amount:
        raise ValueError(f"订单金额必须在 0~{max_order_amount} 之间，收到：{amount}")
    order: dict[str, object] = {
        "id": _next_order_id,
        "goods": goods,
        "amount": amount,
        "status": "待支付",
    }
    _next_order_id += 1
    return order


def close_order(order: dict[str, object]) -> None:
    """关闭订单（直接修改传入的订单字典）。"""
    order["status"] = "已关闭"


def tip(message: str) -> str:
    """生成带统一前缀的提示信息。"""
    return f"【订单】{message}"
