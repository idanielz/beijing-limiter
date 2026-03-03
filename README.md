# 🚗 北京尾号限行查询

根据北京限行规则，自动计算任意日期的限行尾号。

## 功能

- ✅ 支持 13 周自动轮换计算
- ✅ 查询任意日期限行尾号
- ✅ 周末/节假日自动识别

## 当前限行周期

**2025年12月29日 - 2026年3月29日**

| 周一 | 周二 | 周三 | 周四 | 周五 |
|:----:|:----:|:----:|:----:|:----:|
| 3,8 | 4,9 | 5,0 | 1,6 | 2,7 |

## 安装

```bash
git clone https://github.com/idanielz/beijing-limiter.git
cd beijing-limiter
```

## 使用

### 查询今天
```bash
python3 beijing_limiter.py
```

### 查询指定日期
```bash
python3 beijing_limiter.py 2026-04-01
```

### 输出示例
```
📅 2026年03月03日 周二
🚗 限行尾号: 4, 9
```

## 轮换规则

- **基准日期**：2025年12月29日（周一限行 3,8）
- **轮换周期**：每 91 天（13 周）轮换一次
- **轮换方式**：限行尾号顺移（如 3,8 → 2,7 → 1,6...）

## Python 调用

```python
import datetime
import sys
sys.path.insert(0, '.')
from beijing_limiter import get_limited_plates_simple

# 查询今天
plates = get_limited_plates_simple(datetime.now())
print(plates)  # [4, 9]
```

## License

MIT
