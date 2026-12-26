"""微信支付模块。"""

# 支付超时时间（秒）
pay_timeout = 30


def pay(order: dict[str, object]) -> str:
    """完成支付：把订单状态改为已支付。"""
    order["status"] = "已支付"
    return f"微信支付成功：订单 {order['id']}，金额 {order['amount']} 元"


def tip() -> str:
    """支付提示。"""
    return f"请在 {pay_timeout} 秒内完成微信支付"
