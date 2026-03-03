---
name: beijing-limiter
description: 北京尾号限行查询 - 支持自动轮换
metadata: {"clawdbot":{"emoji":"🚗"}}
---

# 北京尾号限行查询

根据13周轮换规则自动计算任意日期的限行尾号。

## 轮换规则

- **基准**：2025年12月29日（周一限行3,8）
- **周期**：每91天（13周）轮换一次
- **方式**：尾号顺移

## 当前周期（2025.12.29 - 2026.3.29）

| 周一 | 周二 | 周三 | 周四 | 周五 |
|------|------|------|------|------|
| 3,8 | 4,9 | 5,0 | 1,6 | 2,7 |

## 查询命令

```bash
# 今天
python3 ~/.openclaw/workspace/scripts/beijing_limiter.py

# 指定日期
python3 ~/.openclaw/workspace/scripts/beijing_limiter.py 2026-04-01
```
