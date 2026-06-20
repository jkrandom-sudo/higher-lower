"""Bilingual strings."""

ALIASES = {"cn": "zh", "ch": "zh", "zh-CN": "zh", "zh-TW": "zh", "en-US": "en", "en-GB": "en"}


STRINGS = {
    "en": {
        "title": "Higher Lower",
        "main_menu": "[P]lay  [H]elp  [S]ettings  S[c]ores  [Q]uit",
        "choice": "Choice: ",
        "bye": "Bye!",
        "unknown": "Unknown choice.",
        "help_title": "Help",
        "help_text": "Guess if the next card rank will be higher, lower, or the same. Use h/l/s, or q to quit.",
        "press_enter": "Press Enter to continue...",
        "settings": "Settings",
        "settings_menu": "1.Language  2.Sound  3.Volume  4.Difficulty  [B]ack",
        "lang": "Language",
        "sound": "Sound",
        "volume": "Volume",
        "difficulty": "Difficulty",
        "on": "on",
        "off": "off",
        "scores": "Scores",
        "no_scores": "No scores yet.",
        "name_prompt": "Name for score: ",
        "saved": "Score saved.",
        "not_saved": "Score not saved.",
        "round_status": "Round {round}/{total} | Score {score} | Streak {streak}",
        "current_card": "Current card: {card}",
        "guess_prompt": "Higher/lower/same? (h/l/s/q): ",
        "invalid_guess": "Invalid guess.",
        "next_card": "Next card: {card}",
        "correct": "Correct! +{points}",
        "incorrect": "Incorrect. Correct answer was {answer}.",
        "result_win": "Great run! {correct}/{total}, score {score}",
        "result_draw": "Close game. {correct}/{total}, score {score}",
        "result_loss": "Game over. {correct}/{total}, score {score}",
        "higher": "higher",
        "lower": "lower",
        "same": "same",
    },
    "zh": {
        "title": "猜牌大小",
        "main_menu": "[P]开始  [H]帮助  [S]设置  [C]排行  [Q]退出",
        "choice": "选择：",
        "bye": "再见！",
        "unknown": "未知选择。",
        "help_title": "帮助",
        "help_text": "猜下一张牌点数是更大、更小还是相同。输入 h/l/s，或 q 退出。",
        "press_enter": "按回车继续...",
        "settings": "设置",
        "settings_menu": "1.语言  2.音效  3.音量  4.难度  [B]返回",
        "lang": "语言",
        "sound": "音效",
        "volume": "音量",
        "difficulty": "难度",
        "on": "开",
        "off": "关",
        "scores": "排行榜",
        "no_scores": "暂无分数。",
        "name_prompt": "输入名字保存分数：",
        "saved": "分数已保存。",
        "not_saved": "未保存分数。",
        "round_status": "第 {round}/{total} 轮 | 分数 {score} | 连对 {streak}",
        "current_card": "当前牌：{card}",
        "guess_prompt": "更大/更小/相同？(h/l/s/q)：",
        "invalid_guess": "无效猜测。",
        "next_card": "下一张：{card}",
        "correct": "正确！+{points}",
        "incorrect": "错误。正确答案是 {answer}。",
        "result_win": "表现出色！{correct}/{total}，分数 {score}",
        "result_draw": "差一点！{correct}/{total}，分数 {score}",
        "result_loss": "游戏结束。{correct}/{total}，分数 {score}",
        "higher": "更大",
        "lower": "更小",
        "same": "相同",
    },
}


def _resolve_lang(lang):
    """Resolve language code, including aliases."""
    if lang in STRINGS:
        return lang
    return ALIASES.get(lang, "en")


def t(lang, key, **kwargs):
    lang = _resolve_lang(lang)
    text = STRINGS.get(lang, STRINGS["en"]).get(key, key)
    try:
        return text.format(**kwargs)
    except Exception:
        return text
