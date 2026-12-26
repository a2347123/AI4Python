"""支付子包：包含微信支付和支付宝两种方式。"""

from . import alipay, wechat

__all__ = ["alipay", "wechat"]
