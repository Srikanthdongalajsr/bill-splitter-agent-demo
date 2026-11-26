"""bill-splitter: split shared bills and settle up."""
from .core import split_equal, balances, settle_up

__all__ = ["split_equal", "balances", "settle_up"]
__version__ = "0.1.0"
