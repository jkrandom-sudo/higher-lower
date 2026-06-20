"""Console Higher Lower game."""
import random
import sys

import higher_lower as core
import i18n
import score as score_mod
import settings as settings_mod
from sound import Sound


class QuitGame(Exception):
    pass


def _print(out, text=""):
    print(text, file=out)


def show_header(settings, out):
    _print(out, "=" * 28)
    _print(out, i18n.t(settings["lang"], "title"))
    _print(out, "=" * 28)


def show_help(settings, input_func=input, out=sys.stdout):
    lang = settings["lang"]
    show_header(settings, out)
    _print(out, i18n.t(lang, "help_title"))
    _print(out, i18n.t(lang, "help_text"))
    input_func(i18n.t(lang, "press_enter"))


def show_scores(settings, input_func=input, out=sys.stdout):
    lang = settings["lang"]
    show_header(settings, out)
    _print(out, i18n.t(lang, "scores"))
    scores = score_mod.load()
    if not scores:
        _print(out, i18n.t(lang, "no_scores"))
    for idx, item in enumerate(scores, 1):
        _print(out, f"{idx}. {item['name']} - {item['score']} ({item['difficulty']})")
    input_func(i18n.t(lang, "press_enter"))


def settings_menu(settings, input_func=input, out=sys.stdout):
    while True:
        lang = settings["lang"]
        show_header(settings, out)
        _print(out, i18n.t(lang, "settings"))
        _print(out, f"{i18n.t(lang, 'lang')}: {settings['lang']}")
        _print(out, f"{i18n.t(lang, 'sound')}: {i18n.t(lang, 'on' if settings['sound'] else 'off')}")
        _print(out, f"{i18n.t(lang, 'volume')}: {settings['volume']}")
        _print(out, f"{i18n.t(lang, 'difficulty')}: {settings['difficulty']}")
        _print(out, i18n.t(lang, "settings_menu"))
        choice = input_func(i18n.t(lang, "choice")).strip().lower()
        if choice == "1":
            settings_mod.cycle_lang(settings)
        elif choice == "2":
            settings_mod.toggle_sound(settings)
        elif choice == "3":
            settings_mod.cycle_volume(settings)
        elif choice == "4":
            settings_mod.cycle_difficulty(settings)
        elif choice in ("b", "q"):
            settings_mod.save(settings)
            return
        else:
            _print(out, i18n.t(lang, "unknown"))


def play_round(settings, sound, input_func=input, out=sys.stdout, rng=None):
    rng = rng or random.Random()
    lang = settings["lang"]
    difficulty = settings["difficulty"]
    total = core.DIFFICULTY_ROUNDS[difficulty]
    deck = core.new_deck(rng)
    current = deck.pop()
    score = correct = streak = best_streak = round_no = 0
    while round_no < total and deck:
        _print(out, i18n.t(lang, "round_status", round=round_no + 1,
                           total=total, score=score, streak=streak))
        _print(out, i18n.t(lang, "current_card", card=core.card_name(current)))
        try:
            raw = input_func(i18n.t(lang, "guess_prompt"))
        except EOFError as exc:
            raise QuitGame() from exc
        if raw.strip().lower() == "q":
            return None
        guess = core.normalize_guess(raw)
        if not guess:
            _print(out, i18n.t(lang, "invalid_guess"))
            sound.incorrect()
            continue
        nxt = deck.pop()
        actual = core.compare_cards(current, nxt)
        _print(out, i18n.t(lang, "next_card", card=core.card_name(nxt)))
        if guess == actual:
            streak += 1
            best_streak = max(best_streak, streak)
            correct += 1
            points = core.points_for(difficulty, streak, same=(actual == "same"))
            score += points
            sound.correct()
            _print(out, i18n.t(lang, "correct", points=points))
        else:
            streak = 0
            sound.incorrect()
            _print(out, i18n.t(lang, "incorrect", answer=i18n.t(lang, actual)))
        current = nxt
        round_no += 1
    result = core.final_rating(correct, round_no)
    if result == "win":
        sound.win()
    elif result == "loss":
        sound.lose()
    _print(out, i18n.t(lang, "result_" + result, correct=correct,
                       total=round_no, score=score))
    return {"result": result, "score": score, "correct": correct,
            "rounds": round_no, "best_streak": best_streak,
            "difficulty": difficulty}


def main_menu(input_func=input, out=sys.stdout):
    settings = settings_mod.load()
    while True:
        lang = settings["lang"]
        sound = Sound(settings["sound"], settings["volume"], out)
        show_header(settings, out)
        _print(out, i18n.t(lang, "main_menu"))
        try:
            choice = input_func(i18n.t(lang, "choice")).strip().lower()
        except EOFError:
            choice = "q"
        if choice == "p":
            try:
                result = play_round(settings, sound, input_func, out)
            except QuitGame:
                _print(out, i18n.t(lang, "bye"))
                return
            if result and result["score"] > 0:
                name = input_func(i18n.t(lang, "name_prompt")).strip()
                if name and len(name) <= 50:
                    score_mod.add(name, result["score"], result["difficulty"])
                    _print(out, i18n.t(lang, "saved"))
                else:
                    _print(out, i18n.t(lang, "not_saved"))
        elif choice == "h":
            show_help(settings, input_func, out)
        elif choice == "s":
            settings_menu(settings, input_func, out)
        elif choice == "c":
            show_scores(settings, input_func, out)
        elif choice == "q":
            _print(out, i18n.t(lang, "bye"))
            return
        else:
            _print(out, i18n.t(lang, "unknown"))


if __name__ == "__main__":
    main_menu()
