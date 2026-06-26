# 黑白法庭 · 使用範例

## 案例 1: 技術決策 — 「應該 deploy 呢個 update 嗎？」

**輸入**: 「我哋應該今晚 deploy backend v2.3.0 去 production，改咗 database schema migration」

**Court 輸出**:
```
⚖️ Court: SPLIT (gap 3.5)
👿 Devil (7/10): Schema migration 在 production 環境有回滾風險，尤其係夜晚冇人 monitor 嘅時候。建議至少 run migration 喺 staging 先，確認 backward compatible。
😇 Angel (3.5/10): 如果 migration 已經喺 staging 測試過，與其等一個禮拜，不如趁 traffic 低嘅時候 deploy，加快 release cycle。
━━━ 有分歧，建議仔細考慮。建議日間低峰期 + rollback plan 準備好先 deploy。
```

## 案例 2: Code Review — 「呢段 code 安全嗎？」

**輸入**: 
```python
def delete_user(user_id):
    db.execute(f"DELETE FROM users WHERE id = {user_id}")
```

**Court 輸出**:
```
⚖️ Court: CONFLICT (gap 5.0)
👿 Devil (8/10): SQL injection！直接 f-string 拼接 user_id 係高危漏洞，攻擊者可以傳入 "1 OR 1=1" 刪晒成個表。強烈反對未修復前使用。
😇 Angel (3/10): 如果 user_id 只係 internal system call 而且已經 sanitize 過，可以 accept。但最好用 parameterized query。
━━━ 衝突！強烈建議改用 parameterized query 先 merge。
```

## 案例 3: 策略決定 — 「應該轉用呢個新 library 嗎？」

**輸入**: 「我哋考慮由 Express.js 轉去 Hono.js，因為效能好啲」

**Court 輸出**:
```
⚖️ Court: SPLIT (gap 3.0)
👿 Devil (5/10): Hono.js 社群相對新，長期維護不確定。遷移成本（改晒所有 middleware/routes）可能大過效能收益。
😇 Angel (8/10): Edge computing 支援、效能提升 3-5x、TypeScript first，長遠值得。可以逐步 migrate 唔使一次性轉晒。
━━━ 有分歧。建議先喺新 endpoint 試用 Hono，逐步過渡。
```
