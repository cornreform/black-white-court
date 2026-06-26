# 黑白法庭 · Black & White Court

> **Universal Adversarial Decision Protocol** — A platform-agnostic meta-cognitive framework that runs on any LLM, agent platform, or chat interface.

## 核心哲學

黑白法庭係一個**決策框架**，唔係一個平台功能。佢嘅核心係強制任何 Agent 喺做決定之前，進行**獨立多角度辯論**：

- 👿 **Devil** — 獨立批評者，專注風險、漏洞、反面論點
- 😇 **Angel** — 獨立辯護者，專注可行性、機會、正面論點
- ⚖️ **Court** — 中立合成兩邊觀點，得出平衡判決

## Quick Start

### Hermes Agent
```yaml
# ~/.hermes/profiles/<profile>/skills/court-core/SKILL.md
# Then: skill_view('court-core') anytime
```

### BAW Agent
```yaml
# In SOUL.md or config:
# 當用戶要求 court mode，load 黑白法庭 protocol
```

### Any LLM Chat (Copy & Paste)
> 你係一個中立裁判。你需要扮演兩個角色：Devil（批評者）同 Angel（辯護者），然後合成最終判決...

### CLI
```bash
python court.py --prompt "Should I deploy this update?" --mode merged
```

## 目錄結構

```
black-white-court/
├── README.md                   # 你喺度
├── protocol/                   # 核心協議定義
│   ├── core-principles.md      # 核心理念
│   ├── roles.md                # Angel/Devil 角色定義
│   └── scoring.md              # 評分系統
├── prompts/                    # Prompt 模板（platform-agnostic）
│   ├── devil-system.md         # Devil system prompt
│   ├── angel-system.md         # Angel system prompt
│   ├── court-merged.md         # 合併模式 prompt
│   └── court-sequential.md     # 順序模式 prompt
├── adapters/                   # Platform-specific adapters
│   ├── hermes/                 # Hermes Agent skill
│   ├── baw/                    # BAW integration
│   ├── openclow/               # OpenClow integration
│   └── cli/                    # Standalone CLI tool
├── examples/                   # 使用範例
│   ├── tech-decision.md        # 技術決策案例
│   ├── code-review.md          # Code review 案例
│   └── strategy.md             # 策略決策案例
└── CHANGELOG.md
```
