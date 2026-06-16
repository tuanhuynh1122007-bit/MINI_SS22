import logging
logging.basicConfig(
    level=logging.INFO, 
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)


def get_shipping_rate(method: str, distance: int) -> float:
    """Trả về chi phí vận chuyển cơ sở dựa trên phương thức và khoảng cách."""
    logger.info(f"Đang tính phí giao hàng cho phương thức {method} với khoảng cách {distance} km")
    
    
    if distance <= 0:
        logger.error(f"Lỗi dữ liệu đầu vào: Khoảng cách {distance} km không hợp lệ.")
        raise ValueError("Distance must be positive")

    if method == "standard":
        base_rate = 15000.0
    elif method == "express":
        base_rate = 30000.0
    elif method == "next_day":
        base_rate = 50000.0
    else:
        base_rate = 20000.0
    if distance >= 20:
        base_rate += 10000.0
        logger.debug(f"Áp dụng phụ thu đường xa cho khoảng cách {distance} km (+10,000 VND)")
        
    return base_rate


def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
    """Tính tổng chi phí vận chuyển cuối cùng
      dựa trên trọng lượng hàng hóa là"""
    if weight < 0:
        raise ValueError("Trọng lượng hàng hóa không được âm")
        
    try:
        base_rate = get_shipping_rate(method, distance)
        total_cost = base_rate + (weight * 2000)
        
        logger.warning(f"Kết quả: Tổng phí vận chuyển = {total_cost} VND")
        return total_cost
        
    except ValueError as e:
        logger.critical(f"Không thể tính phí vận chuyển do lỗi: {e}")
        return -1.0

