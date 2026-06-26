# 黑白法庭 · 安裝手冊

## 系統需求

- Python 3.8+
- 任何 LLM API（OpenAI / xAI / Anthropic / DeepSeek / 任何 OpenAI-compatible API）
- 或者就咁一個 LLM chat interface

## 安裝方式

### 方式 1: 一鍵安裝（推薦）

```bash
curl -fsSL https://raw.githubusercontent.com/cornreform/black-white-court/main/install.sh | bash
```

呢個腳本會自動偵測你嘅平台（Hermes / BAW / Generic），然後安裝對應嘅 adapter。

### 方式 2: 人手安裝

```bash
git clone --depth 1 https://github.com/cornreform/black-white-court.git
cd black-white-court
```

然後根據你嘅平台：

#### Hermes Agent
```bash
mkdir -p ~/.hermes/profiles/sticky/skills/court-core
cp adapters/hermes/SKILL.md ~/.hermes/profiles/sticky/skills/court-core/
cp protocol/*.md ~/.hermes/profiles/sticky/skills/court-core/
cp prompts/*.md ~/.hermes/profiles/sticky/skills/court-core/
```

#### BAW
```bash
cp -r prompts/ ~/BAW/prompts/
# 然後編輯 SOUL.md 加入 court mode 規則（見 AGENTS.md）
```

#### CLI 工具
```bash
pip install httpx  # 或 requests
ln -sf $(pwd)/adapters/cli/court.py ~/.local/bin/court
```

### 方式 3: Copy & Paste（任何 LLM）

就咁將 `prompts/court-merged.md` 嘅內容貼落任何 LLM chat，就即時啟動黑白法庭模式。

## API Key 設定

CLI 工具需要 API key：

```bash
export OPENAI_API_KEY="sk-..."
# 或用 xAI / Grok
export XAI_API_KEY="xai-..."
export COURT_MODEL="gpt-4o-mini"  # 可選
```

## 驗證安裝

```bash
court --prompt "What is 1+1?" --language en
# 預期輸出包含 ⚖️ Court: ALIGNED 同 Devil/Angel 分數
```

## 下一步

- 📖 睇 [AGENTS.md](AGENTS.md) — 如果你想俾其他 AI Agent 自己安裝
- 📖 睇 `examples/` — 使用案例
- 📖 睇 `protocol/` — 核心協議細節
