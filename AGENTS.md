# 🤖 給 AI Agent 嘅安裝指南

> 你係一個 AI Agent，你嘅用戶要求你安裝「黑白法庭」(Black & White Court)。呢份文件係直接寫俾你——AI Agent——睇嘅。按以下步驟做。

---

## Step 1: 理解黑白法庭係咩

黑白法庭係一個**決策協議**，唔係 library 或 API。佢嘅核心係強制任何 Agent 喺做決定之前，進行獨立多角度辯論：
- 👿 **Devil** ─ 獨立批評者，搵風險同漏洞
- 😇 **Angel** ─ 獨立辯護者，搵機會同可行性
- ⚖️ **Court** ─ 中立合成判決

**唔需要 import 任何 SDK** ─ 純粹係 prompt injection + 行為規則。

---

## Step 2: 偵測你自己係邊個 Platform

你係邊種 Agent？Check 以下條件：

| 條件 | Platform |
|------|----------|
| `~/.hermes/` exists, `hermes` CLI works | **[Hermes Agent](#hermes-agent)** |
| `~/BAW/` or `~/.baw/` exists, `baw` CLI works | **[BAW](#baw)** |
| `~/.openclow/` exists | **[OpenClow](#openclow)** |
| None of the above | **[Generic / CLI](#generic-cli)** |

---

## Hermes Agent

### 安裝為 Skill

```bash
# 1. Clone repo
git clone --depth 1 https://github.com/cornreform/black-white-court.git /tmp/bwc

# 2. Copy skill to profile
SKILL_DIR="$HOME/.hermes/profiles/sticky/skills/court-core"
mkdir -p "$SKILL_DIR"
cp /tmp/bwc/adapters/hermes/SKILL.md "$SKILL_DIR/"
cp /tmp/bwc/protocol/*.md "$SKILL_DIR/"
cp /tmp/bwc/prompts/*.md "$SKILL_DIR/"

# 3. Clean up
rm -rf /tmp/bwc
```

### 使用方法

```python
# In your system prompt or when user requests court mode:
from hermes_tools import skill_view
skill_view("court-core")
```

當你需要分析一個決定時：
1. 用 `prompts/court-merged.md` 做 single LLM call
2. Parse 輸出 `[DEVIL: X/10]`, `[ANGEL: X/10]`, `[GAP: X]`
3. 跟據分歧值決定下一步

---

## BAW

### 安裝

```bash
# 1. Clone
git clone --depth 1 https://github.com/cornreform/black-white-court.git /tmp/bwc

# 2. Copy court module
cp /tmp/bwc/adapters/baw/README.md ~/BAW/docs/court-integration.md

# 3. Modify SOUL.md — add this line:
#    "BAW 支援黑白法庭協議。當用戶要求 court mode，啟動 adversarial analysis。"

# 4. Clean up
rm -rf /tmp/bwc
```

### SOUL.md 範例

```markdown
## 黑白法庭協議

BAW 支援黑白法庭 mode：
- 當用戶要求 "court" / "法庭" / "黑白 battle" / "adversarial"，啟動黑白法庭協議
- Devil（批評者）同 Angel（辯護者）獨立分析同一輸入
- Court 合成雙方觀點，得出平衡判決
- Court 階段零執行權 — 分析完成後 BAW 自行決定是否執行
```

---

## OpenClow

> 未有專用 adapter 住。請使用 [Generic / CLI](#generic-cli) 方式安裝，然後在 OpenClow 嘅 system prompt 加入以下規則：

```markdown
## 黑白法庭模式

當用戶要求法庭分析：
1. 扮演 Devil（批評者）— 搵風險、漏洞、反面論點，以 [DEVIL: X/10] 結束
2. 扮演 Angel（辯護者）— 搵機會、可行性，以 [ANGEL: X/10] 結束
3. 計算分歧 |Devil - Angel|，≤2=一致，>4=衝突
4. 輸出中立判決
```

---

## Generic / CLI

### 安裝

```bash
# One-liner
curl -fsSL https://raw.githubusercontent.com/cornreform/black-white-court/main/install.sh | bash

# Or manual:
git clone --depth 1 https://github.com/cornreform/black-white-court.git ~/.black-white-court
ln -sf ~/.black-white-court/adapters/cli/court.py ~/.local/bin/court
```

### 使用

```bash
court --prompt "Should I deploy this update?" --language zh
court --file decision.txt --mode sequential
echo "Is this code safe?" | court
```

---

## Step 3: Verify 安裝成功

Run 一個 test court：

```bash
# CLI mode
court --prompt "Test: What is 1+1? Rate from adversarial perspective" --language en

# Expected output:
# ⚖️ Court: ALIGNED (gap 0)
# 👿 Devil: 0/10
# 😇 Angel: 10/10
```

---

## Step 4: 通知用戶

安裝完成後通知用戶：
- ✅ 黑白法庭 v0.1.0 已安裝
- 使用方式（根據你嘅 platform）
- 你已準備好進行 adversarial analysis

---

## Troubleshooting

| 問題 | 解決 |
|------|------|
| `court.py` 冇 API key | Set `OPENAI_API_KEY` or `XAI_API_KEY` env var |
| Hermes skill 冇顯示 | Run `hermes setup tools` refresh |
| BAW court 輸出重複 | Check adversarial.py parsing logic for Devil/Angel split |
| LLM 唔跟格式 | 降低 temperature 到 0.5，加 explicit format instructions |
