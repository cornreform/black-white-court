# 黑白法庭 · BAW Integration

## 安裝

喺 BAW 嘅 `SOUL.md` 加入：

```markdown
## 黑白法庭協議

BAW 支援黑白法庭 mode：
- 當用戶要求 "court" / "法庭" / "黑白 battle"，啟動黑白法庭協議
- Devil（批評者）同 Angel（辯護者）獨立分析同一輸入
- Court 合成雙方觀點，得出平衡判決
- Court 階段零執行權 — 分析完成後 BAW 自行決定
```

或者將 `core/adversarial.py` 放入 BAW 嘅 `core/` 目錄。

## 使用方法

原 BAW 已有完整 integration：
- `core/adversarial.py` — DevilVoice, AngelVoice, AdversarialCourt classes
- `Devil/10` 同 `Angel/10` 評分系統
- Merged mode（1 LLM call）同 Sequential mode（2 LLM calls）
- 自動分歧檢測同警告

### 設定

```yaml
# config.yaml
adversarial:
  enabled: true
  mode: merged          # merged | sequential
  warn_threshold: 2     # Gap threshold for warning
```

### 觸發

任何 BAW response 如果 gap > threshold，會自動顯示：
```
⚖️ Court: split (gap 3.0)
👿 Devil (7/10): [分析...]
😇 Angel (4/10): [分析...]
```
