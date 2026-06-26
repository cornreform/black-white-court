# 黑白法庭 · 評分系統

## 分數定義

每個角色獨立俾出 **X/10 分數**：

- **Devil Score (D)**: 風險分數 — 0=安全，10=極度危險
- **Angel Score (A)**: 支持分數 — 0=冇價值，10=極力推薦

## 分歧計算

```
分歧值 = |D - A|
```

## 分歧等級

| 分歧值 | 狀態 | Emoji | 含義 |
|--------|------|-------|------|
| 0-2 | **aligned** (一致) | ✅ | 雙方共識，可以直接行動 |
| 2.1-4 | **split** (分歧) | ⚠️ | 有意見分歧，需權衡 |
| 4.1-10 | **conflict** (衝突) | 🔥 | 強烈分歧，需進一步討論 |

## 合成判決邏輯

```
if gap <= 2:
    # 一致 — 跟隨較高分數嗰方嘅建議
    verdict = "一致通過"
    action = "proceed" if avg(A, 10-D) >= 5 else "block"

elif gap <= 4:
    # 分歧 — 需要權衡
    verdict = "有保留"
    action = "proceed_with_caution"

else:
    # 衝突 — 唔應該直接行動
    verdict = "需要更多討論"
    action = "gather_more_info"
```

## Token 成本追蹤

建議每次 Court session 記錄：
- 輸入 tokens（Devil + Angel + 可能嘅 Court）
- 輸出 tokens
- 總成本
