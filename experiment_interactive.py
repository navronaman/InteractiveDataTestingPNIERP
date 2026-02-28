#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
CircleSquare – Interactive Sternberg Memory Task
A clean, interactive rewrite of the PsychoPy builder experiment.

Participant studies 4 consonant letters, then sees a probe letter and presses:
  1 = letter IS present in the study set  (target trial)
  2 = letter is NOT in the study set       (lure trial)

EEG photosensor dot colors:
  GRAY = target (CorrectAnswer == 2, correct key = "1")
  RED  = lure   (CorrectAnswer == 1, correct key = "2")
"""

from psychopy import visual, core, event, gui, logging
import numpy as np
from numpy.random import shuffle, choice as randchoice
import os
import csv
import datetime

# ──────────────────────────────────────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────────────────────────────────────
LETTER_LIST = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M",
               "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]

STUDY_DURATION   = 2.0   # seconds to show the study string
TEST_DURATION    = 3.0   # maximum time allowed for probe response
FIXATION_DURATION = 0.95 # seconds for fixation cross

N_PRACTICE_TRIALS = 8    # must be even
N_MAIN_TRIALS     = 144  # per block; must be even
N_MAIN_BLOCKS     = 4
BREAK_EVERY       = 36   # trials between mid-block break prompts

FEEDBACK_DURATION = 0.5  # seconds to show correct/incorrect feedback

DOT_POS    = (0.4, -0.4)  # position of photosensor dot (norm units)
DOT_RADIUS = 0.04


# ──────────────────────────────────────────────────────────────────────────────
# Sequence generation (ported from main.py Create_Sequences logic)
# ──────────────────────────────────────────────────────────────────────────────
def initialize_digit_deck():
    digits = list(range(20))
    shuffle(digits)
    return digits


def get_next_digit(deck):
    if not deck:
        deck.extend(initialize_digit_deck())
    shuffle(deck)
    return deck.pop()


def get_least_used_digit(available_digits, usage_counter):
    min_usage = min(usage_counter[d] for d in available_digits)
    least_used = [d for d in available_digits if usage_counter[d] == min_usage]
    return randchoice(least_used)


def generate_trial_list(n_trials):
    """Generate balanced target/lure trial list (n_trials must be even)."""
    target_usage  = {i: 0 for i in range(20)}
    lure_usage    = {i: 0 for i in range(20)}
    pos_usage     = {p: {i: 0 for i in range(20)} for p in range(4)}

    target_deck = initialize_digit_deck()
    lure_deck   = initialize_digit_deck()
    x = 1

    trials_list = []
    test_list   = []

    for i in range(n_trials):
        correct_answer = (i % 2) + 1  # alternates 2, 1, 2, 1 …
        study_digits = [None] * 4

        if correct_answer == 2:  # target trial
            target_pos = x % 4
            x += 1
            test_item = None
            while study_digits[target_pos] is None:
                candidate = get_next_digit(target_deck)
                if pos_usage[target_pos][candidate] < 1:
                    study_digits[target_pos] = candidate
                    pos_usage[target_pos][candidate] += 1
                    test_item = candidate
            available = [d for d in range(20) if d != test_item]
            shuffle(available)
            for j in range(4):
                if study_digits[j] is None:
                    sel = get_least_used_digit(available, target_usage)
                    study_digits[j] = sel
                    target_usage[sel] += 1
                    available.remove(sel)

        else:  # lure trial (correct_answer == 1)
            test_item = get_next_digit(lure_deck)
            available = [d for d in range(20) if d != test_item]
            shuffle(available)
            for k in range(4):
                if study_digits[k] is None:
                    sel = get_least_used_digit(available, lure_usage)
                    study_digits[k] = sel
                    lure_usage[sel] += 1
                    available.remove(sel)

        trials_list.append(study_digits)
        test_list.append(test_item)

    combined = list(zip(trials_list, test_list))
    shuffle(combined)
    trials_list, test_list = zip(*combined)
    return list(trials_list), list(test_list)


# ──────────────────────────────────────────────────────────────────────────────
# Participant info dialog
# ──────────────────────────────────────────────────────────────────────────────
def get_participant_info():
    dlg = gui.Dlg(title="CircleSquare Experiment")
    dlg.addField("Participant ID:", "")
    dlg.addField("Session:", "1")
    dlg.addField("Age:", "")
    dlg.addField("Gender (M/F/NB/O):", "")
    dlg_data = dlg.show()
    if not dlg.OK:
        core.quit()

    participant_id = str(dlg_data[0]).strip()
    session        = str(dlg_data[1]).strip()

    if not participant_id:
        print("ERROR: Participant ID cannot be empty.")
        core.quit()

    return {
        "participant_id": participant_id,
        "session":        session,
        "age":            str(dlg_data[2]).strip(),
        "gender":         str(dlg_data[3]).strip(),
    }


# ──────────────────────────────────────────────────────────────────────────────
# Output CSV
# ──────────────────────────────────────────────────────────────────────────────
CSV_COLUMNS = [
    "participant_id", "session", "block_number", "trial_number",
    "study_string", "probe_letter", "trial_type", "circle_color",
    "correct_response", "participant_response", "correct", "reaction_time_ms",
]


def open_output_csv(participant_info):
    os.makedirs("data", exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = os.path.join(
        "data",
        f"{participant_info['participant_id']}_{participant_info['session']}_{timestamp}.csv"
    )
    f   = open(filename, "w", newline="", encoding="utf-8")
    writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
    writer.writeheader()
    return f, writer, filename


def write_trial(writer, participant_info, block_number, trial_number,
                study_digits, test_item, correct_answer,
                response_key, rt_s):
    study_letters = "".join(LETTER_LIST[d] for d in study_digits)
    probe_letter  = LETTER_LIST[test_item]
    trial_type    = "target" if correct_answer == 2 else "lure"
    circle_color  = "gray"  if correct_answer == 2 else "red"
    correct_resp  = "1"     if correct_answer == 2 else "2"
    is_correct    = (response_key == correct_resp) if response_key else False
    rt_ms         = round(rt_s * 1000, 2) if rt_s is not None else None

    writer.writerow({
        "participant_id":       participant_info["participant_id"],
        "session":              participant_info["session"],
        "block_number":         block_number,
        "trial_number":         trial_number,
        "study_string":         study_letters,
        "probe_letter":         probe_letter,
        "trial_type":           trial_type,
        "circle_color":         circle_color,
        "correct_response":     correct_resp,
        "participant_response": response_key if response_key else "",
        "correct":              is_correct,
        "reaction_time_ms":     rt_ms if rt_ms is not None else "",
    })


# ──────────────────────────────────────────────────────────────────────────────
# PsychoPy window and stimuli
# ──────────────────────────────────────────────────────────────────────────────
def create_window():
    win = visual.Window(
        size=[1920, 1080],
        fullscr=True,
        screen=0,
        winType="pyglet",
        allowGUI=False,
        color="black",
        colorSpace="rgb",
        units="norm",
    )
    return win


def create_stimuli(win):
    stim = {}

    stim["fixation"] = visual.TextStim(
        win, text="+", color="white", height=0.12, pos=(0, 0)
    )

    stim["study_text"] = visual.TextStim(
        win, text="", color="white", height=0.12, pos=(0, 0)
    )

    stim["probe_text"] = visual.TextStim(
        win, text="", color="white", height=0.12, pos=(0, 0)
    )

    stim["dot"] = visual.Circle(
        win,
        radius=DOT_RADIUS,
        pos=DOT_POS,
        fillColor="black",
        lineColor="black",
        units="norm",
    )

    stim["instructions"] = visual.TextStim(
        win, text="", color="white", height=0.07, pos=(0, 0),
        wrapWidth=1.8, alignText="center"
    )

    stim["feedback"] = visual.TextStim(
        win, text="", color="white", height=0.10, pos=(0, 0)
    )

    return stim


# ──────────────────────────────────────────────────────────────────────────────
# Helper: show text and wait for space / any key
# ──────────────────────────────────────────────────────────────────────────────
def show_message(win, stim, text, wait_keys=("space",), escape_allowed=True):
    stim["instructions"].setText(text)
    stim["instructions"].draw()
    win.flip()
    keys = event.waitKeys(keyList=list(wait_keys) + (["escape"] if escape_allowed else []))
    if "escape" in keys:
        confirm_quit(win, stim)
    return keys


def confirm_quit(win, stim):
    stim["instructions"].setText(
        "Are you sure you want to quit?\n\nPress Q to quit, or any other key to continue."
    )
    stim["instructions"].draw()
    win.flip()
    keys = event.waitKeys()
    if "q" in keys:
        win.close()
        core.quit()


# ──────────────────────────────────────────────────────────────────────────────
# Single trial
# ──────────────────────────────────────────────────────────────────────────────
def run_trial(win, stim, study_digits, test_item, correct_answer,
              give_feedback=False):
    """
    Run one study–fixation–test trial.

    Returns: (response_key, rt_seconds)  — response_key is None if no response
    """
    # --- Study phase ---
    study_letters = " ".join(LETTER_LIST[d] for d in study_digits)
    stim["study_text"].setText(study_letters)
    stim["dot"].setFillColor("black")
    stim["dot"].setLineColor("black")

    study_clock = core.Clock()
    while study_clock.getTime() < STUDY_DURATION:
        stim["study_text"].draw()
        stim["dot"].draw()
        win.flip()
        if event.getKeys(["escape"]):
            confirm_quit(win, stim)

    # --- Fixation ---
    fix_clock = core.Clock()
    while fix_clock.getTime() < FIXATION_DURATION:
        stim["fixation"].draw()
        stim["dot"].draw()
        win.flip()
        if event.getKeys(["escape"]):
            confirm_quit(win, stim)

    # --- Test phase ---
    probe_letter = LETTER_LIST[test_item]
    circle_color = "gray" if correct_answer == 2 else "red"
    correct_key  = "1"   if correct_answer == 2 else "2"

    stim["probe_text"].setText(probe_letter)
    stim["dot"].setFillColor(circle_color)
    stim["dot"].setLineColor(circle_color)

    event.clearEvents()

    response_key = None
    rt_seconds   = None
    test_clock   = core.Clock()

    while test_clock.getTime() < TEST_DURATION:
        stim["probe_text"].draw()
        stim["dot"].draw()
        win.flip()

        keys = event.getKeys(keyList=["1", "2", "escape"], timeStamped=test_clock)
        for key, t in keys:
            if key == "escape":
                confirm_quit(win, stim)
            elif response_key is None:
                response_key = key
                rt_seconds   = t
                break
        if response_key is not None:
            break

    # --- Feedback (practice only) ---
    if give_feedback and response_key is not None:
        is_correct = (response_key == correct_key)
        feedback_text = "Correct!" if is_correct else f"Incorrect  (correct: {correct_key})"
        feedback_color = "lime" if is_correct else "red"
        stim["feedback"].setText(feedback_text)
        stim["feedback"].setColor(feedback_color)
        stim["feedback"].draw()
        win.flip()
        core.wait(FEEDBACK_DURATION)
    elif give_feedback and response_key is None:
        stim["feedback"].setText("Too slow!")
        stim["feedback"].setColor("yellow")
        stim["feedback"].draw()
        win.flip()
        core.wait(FEEDBACK_DURATION)

    return response_key, rt_seconds


# ──────────────────────────────────────────────────────────────────────────────
# Block runner
# ──────────────────────────────────────────────────────────────────────────────
def run_block(win, stim, writer, participant_info,
              block_number, trials_list, test_list,
              give_feedback=False):
    n = len(trials_list)
    for t_idx in range(n):
        # Mid-block break (not at the very start)
        if t_idx > 0 and t_idx % BREAK_EVERY == 0:
            pct = int(100 * t_idx / n)
            show_message(
                win, stim,
                f"Good work — take a short break.\n\n"
                f"You are {pct}% through this block.\n\n"
                f"Press SPACE when you are ready to continue.",
            )

        study_digits   = trials_list[t_idx]
        test_item      = test_list[t_idx]
        correct_answer = 2 if test_item in study_digits else 1

        response_key, rt_s = run_trial(
            win, stim,
            study_digits, test_item, correct_answer,
            give_feedback=give_feedback,
        )

        write_trial(
            writer, participant_info,
            block_number=block_number,
            trial_number=t_idx + 1,
            study_digits=study_digits,
            test_item=test_item,
            correct_answer=correct_answer,
            response_key=response_key,
            rt_s=rt_s,
        )


# ──────────────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────────────
def main():
    # Participant info
    participant_info = get_participant_info()

    # Window & stimuli
    win  = create_window()
    stim = create_stimuli(win)

    # Output file
    csv_file, writer, out_path = open_output_csv(participant_info)

    try:
        # ── Welcome ──────────────────────────────────────────────────────────
        show_message(
            win, stim,
            "Welcome to the Memory Task.\n\n"
            "You will study 4 letters, then decide whether a probe letter\n"
            "was in the study set.\n\n"
            "  Press  1  if the letter WAS in the study set.\n"
            "  Press  2  if the letter was NOT in the study set.\n\n"
            "Press SPACE to continue.",
        )

        # ── Practice ─────────────────────────────────────────────────────────
        show_message(
            win, stim,
            "PRACTICE BLOCK\n\n"
            "You will now complete a short practice with feedback.\n\n"
            "Press SPACE to begin.",
        )

        prac_trials, prac_test = generate_trial_list(N_PRACTICE_TRIALS)
        run_block(
            win, stim, writer, participant_info,
            block_number=0,
            trials_list=prac_trials,
            test_list=prac_test,
            give_feedback=True,
        )

        show_message(
            win, stim,
            "Practice complete!\n\n"
            "The main experiment will now begin.\n"
            "There are 4 blocks. You will have a break between each block.\n\n"
            "Press SPACE when you are ready to start.",
        )

        # ── Main blocks ───────────────────────────────────────────────────────
        for block_num in range(1, N_MAIN_BLOCKS + 1):
            block_trials, block_test = generate_trial_list(N_MAIN_TRIALS)

            show_message(
                win, stim,
                f"BLOCK {block_num} of {N_MAIN_BLOCKS}\n\n"
                f"Remember:\n"
                f"  1 = letter WAS in the study set\n"
                f"  2 = letter was NOT in the study set\n\n"
                "Press SPACE to begin.",
            )

            run_block(
                win, stim, writer, participant_info,
                block_number=block_num,
                trials_list=block_trials,
                test_list=block_test,
                give_feedback=False,
            )

            if block_num < N_MAIN_BLOCKS:
                show_message(
                    win, stim,
                    f"Block {block_num} complete — great work!\n\n"
                    f"Take a break. {N_MAIN_BLOCKS - block_num} block(s) remaining.\n\n"
                    "Press SPACE when you are ready to continue.",
                )

        # ── End ───────────────────────────────────────────────────────────────
        show_message(
            win, stim,
            "All done! Thank you for participating.\n\n"
            f"Your data has been saved to:\n{out_path}\n\n"
            "Press SPACE to exit.",
        )

    finally:
        csv_file.close()
        win.close()
        core.quit()


if __name__ == "__main__":
    main()
