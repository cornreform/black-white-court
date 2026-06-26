# 黑白法庭 · Black & White Court

> **Universal Adversarial Decision Protocol** — A platform-agnostic meta-cognitive framework that forces any AI Agent, LLM, or chat interface to engage in multi-perspective debate before making decisions.

⚖️ Devil vs Angel → Neutral verdict.

---

## 🚀 Quick Install

### One-liner (auto-detect platform)
```bash
curl -fsSL https://raw.githubusercontent.com/cornreform/black-white-court/main/install.sh | bash
```

### Or for AI Agents
Read **[AGENTS.md](AGENTS.md)** — written specifically for AI agents to self-install.

### Manual per platform

| Platform | Method |
|----------|--------|
| **Hermes Agent** | `cp adapters/hermes/SKILL.md → ~/.hermes/skills/court-core/` |
| **BAW** | `cp adapters/baw/README.md → ~/BAW/docs/ + add SOUL.md rule` |
| **Any LLM Chat** | Copy-paste prompts from `prompts/` directory |
| **CLI** | `pip install httpx` then `python adapters/cli/court.py` |

---

## 核心哲學

黑白法庭係一個**決策框架**，唔係一個平台功能。佢嘅核心係強制任何 Agent 喺做決定之前，進行**獨立多角度辯論**：

- 👿 **Devil** — 獨立批評者，專注風險、漏洞、反面論點
- 😇 **Angel** — 獨立辯護者，專注可行性、機會、正面論點
- ⚖️ **Court** — 中立合成兩邊觀點，得出平衡判決

**無 SDK、無 API、無 vendor lock-in** — 只有 prompt engineering + 行為規則。

---

## 目錄結構

```
black-white-court/
├── README.md            ← 呢度
├── AGENTS.md            ← AI Agent 嘅安裝指南（佢哋自己睇）
├── INSTALL.md           ← 詳細安裝手冊
├── install.sh           ← 一鍵安裝腳本
├── protocol/            ← 核心協議定義（通街用得）
│   ├── core-principles.md
│   ├── roles.md
│   └── scoring.md
├── prompts/             ← Prompt 模板（platform-agnostic）
│   ├── devil-system.md
│   ├── angel-system.md
│   ├── court-merged.md
│   └── court-sequential.md
├── adapters/            ← Platform-specific adapters
│   ├── hermes/SKILL.md
│   ├── baw/README.md
│   ├── openclow/ (coming soon)
│   └── cli/court.py
├── examples/
└── CHANGELOG.md
```

---

## 核心概念

### 評分系統

每個角色獨立俾出 **X/10** 分數：

| 分歧值 | 狀態 | 行動建議 |
|--------|------|----------|
| ≤2 | ✅ Aligned | 直接行動 |
| 2.1-4 | ⚠️ Split | 需權衡 |
| >4 | 🔥 Conflict | 需進一步討論 |

### 角色定義

**👿 Devil** ─ 獨立批評者。故意從反面分析，搵風險同漏洞。**可以違抗用戶**。

**😇 Angel** ─ 獨立辯護者。故意從正面分析，搵機會同可行性。**可以同意用戶**。

**⚖️ Court** ─ 中立裁判。接收兩邊分析，計算分歧值，輸出合成判決。

---

## 使用方式

### Merged Mode（預設）— 1 次 LLM Call

最快，Devil 同 Angel 喺同一個 response 入面各自陳述。適合大部分日常決定。

### Sequential Mode — 3 次 LLM Call

Devil → Angel → Court 各自獨立 call。適合高風險決定。

---

## License

MIT — 自由使用、修改、分發。
