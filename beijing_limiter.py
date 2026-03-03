#!/usr/bin/env python3
"""
北京尾号限行查询脚本
基于13周轮换规则，计算任意日期的限行尾号

当前周期: 2025年12月29日 - 2026年3月29日
"""

from datetime import datetime, timedelta

# 当前周期的限行规则（2025年12月29日 - 2026年3月29日）
# 周一: 3,8 | 周二: 4,9 | 周三: 5,0 | 周四: 1,6 | 周五: 2,7
CURRENT_RULES = {
    1: [3, 8],  # 周一
    2: [4, 9],  # 周二
    3: [5, 0],  # 周三
    4: [1, 6],  # 周四
    5: [2, 7],  # 周五
}

# 当前周期的起止日期
PERIOD_START = datetime(2025, 12, 29)
PERIOD_END = datetime(2026, 3, 29)

# 轮换周期：13周（约91天）
ROTATION_WEEKS = 13
ROTATION_DAYS = ROTATION_WEEKS * 7


def get_rotation_count(start_date: datetime, target_date: datetime) -> int:
    """计算从起始日期到目标日期经历了几次轮换"""
    if target_date <= start_date:
        return 0
    delta = (target_date - start_date).days
    return delta // ROTATION_DAYS


def get_limited_plates(date: datetime, reference_date: datetime = None, reference_rules: dict = None) -> list:
    """
    查询指定日期的限行尾号
    
    Args:
        date: 要查询的日期
        reference_date: 参考日期（已知限行规则的日期），默认为2026年3月2日（周一）
        reference_rules: 参考日期对应的限行规则
    
    Returns:
        限行尾号列表
    """
    if reference_date is None:
        # 默认参考：2026年3月3日（周二），规则是4和9
        reference_date = datetime(2026, 3, 3)
    
    if reference_rules is None:
        reference_rules = BASE_RULES.copy()
    
    # 调整后的规则（经过rotation次轮换）
    rotation = get_rotation_count(reference_date, date)
    
    # 轮换规则：每次轮换，限行尾号整体顺延
    # 例如：周一从[5,0]变成[4,9]，再变成[3,8]...
    adjusted_rules = {}
    for weekday, plates in reference_rules.items():
        new_weekday = ((weekday - 1 + rotation) % 5) + 1
        # 尾号也顺移 rotation 位
        new_plates = [(p - rotation) % 10 for p in plates]
        adjusted_rules[new_weekday] = new_plates
    
    weekday = date.weekday() + 1  # 转为1-5
    if weekday in adjusted_rules:
        return sorted(adjusted_rules[weekday])
    return []


def get_limited_plates_simple(date: datetime) -> list:
    """
    自动计算限行尾号（支持跨周期轮换）
    当前周期: 2025年12月29日 - 2026年3月29日
    之后每13周轮换一次
    """
    # 基准周期开始日期
    base_start = datetime(2025, 12, 29)
    
    # 计算从基准日期到目标日期经历了几轮（每91天一轮）
    if date < base_start:
        return []  # 太早，不支持
    
    days_diff = (date - base_start).days
    rotations = days_diff // ROTATION_DAYS
    
    # 原始规则（2025年12月29日这轮）
    # 周一: 3,8 | 周二: 4,9 | 周三: 5,0 | 周四: 1,6 | 周五: 2,7
    base_rules = {
        1: [3, 8],
        2: [4, 9],
        3: [5, 0],
        4: [1, 6],
        5: [2, 7],
    }
    
    # 计算当前日期是周几 (0=周一 ... 4=周五)
    weekday = date.weekday()
    if weekday >= 5:  # 周六、周日
        return []
    
    # 根据轮换次数计算实际限行尾号
    # 每轮顺移 rotations 位
    day_index = weekday + 1  # 转为1-5
    original_plates = base_rules[day_index]
    current_plates = [(p - rotations) % 10 for p in original_plates]
    
    return sorted(current_plates)


def print_limited_info(date: datetime):
    """打印指定日期的限行信息"""
    weekday_names = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
    weekday_cn = weekday_names[date.weekday()]
    
    plates = get_limited_plates_simple(date)
    
    print(f"📅 {date.strftime('%Y年%m月%d日')} {weekday_cn}")
    if plates:
        print(f"🚗 限行尾号: {', '.join(map(str, plates))}")
    else:
        print(f"✅ 周末/节假日，不限行")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        # 命令行参数：查询指定日期
        date_str = sys.argv[1]
        try:
            date = datetime.strptime(date_str, "%Y-%m-%d")
            print_limited_info(date)
        except ValueError:
            print("格式错误，请使用 YYYY-MM-DD")
    else:
        # 默认查询今天
        today = datetime.now()
        print_limited_info(today)
        
        # 打印接下来几天的限行
        print("\n📅 接下来几天:")
        for i in range(1, 7):
            future = today + timedelta(days=i)
            if future.weekday() < 5:  # 工作日
                print_limited_info(future)
