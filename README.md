# 猜牌大小 / Higher Lower

一个使用 Python 标准库实现的控制台猜牌小游戏。玩家根据当前牌猜下一张牌的点数会更大、更小还是相同，支持中英双语、难度设置、音效、音量、排行榜和自动化测试。

A pure Python standard-library console card guessing game. Guess whether the next card rank will be higher, lower, or the same as the current card. Includes bilingual zh/en UI, difficulty settings, terminal sound, volume control, score history, and automated tests.

## 功能 / Features

- 纯 Python 标准库，无第三方依赖 / Pure Python stdlib, no third-party dependencies
- 标准 52 张牌牌组 / Standard 52-card deck
- 猜更大、更小或相同 / Guess higher, lower, or same
- 中英双语界面，可在设置中切换 / Bilingual zh/en UI with language toggle
- 三档难度：easy / normal / hard / Three difficulty levels
- 连对加分，相同点数高倍奖励 / Streak bonus and triple base reward for same-rank guesses
- JSON 持久化设置和排行榜 / JSON-persistent settings and top scores
- 终端铃声音效，音量 0-3 / Terminal bell sound with volume 0-3
- 自动化测试覆盖核心逻辑、菜单、设置、音效和分数 / Automated tests for core logic, menus, settings, sound, and scores

## 快速开始 / Quick start

```bash
cd ~/games/higher-lower
python3 game.py
```

## 操作 / Controls

主菜单 / Main menu:

| 输入 / Input | 作用 / Action |
|---|---|
| `p` | 开始游戏 / play |
| `h` | 查看帮助 / help |
| `s` | 设置语言、音效、音量、难度 / settings |
| `c` | 查看排行榜 / scores |
| `q` | 退出 / quit |

游戏中 / During a round:

| 输入 / Input | 作用 / Action |
|---|---|
| `h` / `higher` / `大` | 猜下一张更大 / next card is higher |
| `l` / `lower` / `小` | 猜下一张更小 / next card is lower |
| `s` / `same` / `一样` | 猜下一张相同 / next card has same rank |
| `q` | 退出本轮 / quit round |

## 难度与计分 / Difficulty and scoring

| 难度 / Difficulty | 轮数 / Rounds | 基础分 / Base points |
|---|---:|---:|
| easy | 8 | 10 |
| normal | 10 | 15 |
| hard | 12 | 20 |

普通正确得分 / Correct guess points:

```text
base_points + (streak - 1) * 3
```

猜中相同点数时基础分三倍：
For a correct same-rank guess, the base points are tripled:

```text
base_points * 3 + (streak - 1) * 3
```

比赛评级 / Result rating:

- 正确率 >= 70%：胜利 / win
- 正确率 >= 50%：平局 / draw
- 否则：失败 / loss

## 测试 / Tests

```bash
cd ~/games/higher-lower
python3 -m py_compile game.py higher_lower.py i18n.py settings.py score.py sound.py
python3 tests/run_tests.py
```

当前测试数量 / Current test count: 59.

## 文件结构 / Project layout

```text
higher-lower/
├── game.py             # 主菜单与交互流程 / menus and gameplay
├── higher_lower.py     # 核心牌组与计分逻辑 / core deck and scoring logic
├── i18n.py             # 中英文本 / bilingual strings
├── settings.py         # 设置保存 / settings persistence
├── score.py            # 排行榜 / scoreboard
├── sound.py            # 终端音效 / terminal sound
└── tests/
    ├── test_core.py
    ├── test_game.py
    ├── test_modules.py
    └── run_tests.py
```
