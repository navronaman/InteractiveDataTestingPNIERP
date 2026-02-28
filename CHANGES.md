# CircleSquare – Change Log

**Date:** 2026-02-27
**Experiment:** PsychoPy Sternberg memory task
**Files modified:** `main.py`
**Files created:** `experiment_interactive.py`

---

## Background

Participants study 4 consonant letters, then see a probe letter and press:

| Key | Meaning |
|-----|---------|
| `1` | Letter **IS** in the study set (target trial) |
| `2` | Letter is **NOT** in the study set (lure trial) |

A circle/dot on screen changes color to signal the trial type to an EEG photosensor.

| CorrectAnswer value | Trial type | Circle color | Correct key |
|---------------------|------------|--------------|-------------|
| `2` | target | GRAY | `1` |
| `1` | lure | RED | `2` |

---

## Change 1 — Circle/Dot Color Fix (`main.py`)

### Problem

All 5 test-phase polygon color assignments were broken and inconsistent with each other. Examples of the broken logic found:

```python
# practice (code_18) — wrong colors, wrong condition order
if CorrectAnswer == 1:
    fillColor = "black"
elif CorrectAnswer == 2:
    fillColor = "white"
else:
    fillColor = "red"

# block 1 (code_6) — "white" instead of gray; unreachable else
if CorrectAnswer == 1:
    fillColor = "white"
elif CorrectAnswer == 0:       # CorrectAnswer is never 0
    fillColor = "black"
else:
    fillColor = "red"
```

### Fix

Applied the same correct logic to all 5 locations:

```python
if CorrectAnswer == 2:    # target — letter present
    fillColor = "gray"
else:                     # lure — letter absent
    fillColor = "red"
```

### Locations changed

| Block | Code tag | Line (approx) | Shape variable |
|-------|----------|---------------|----------------|
| Practice test | `code_18` | 2342 | `polygon2_5` |
| Main block 1 | `code_6` | 3437 | `polygon2` |
| Main block 2 | `code_11` | 5111 | `polygon_probe` |
| Main block 3 | `code_13` | 6782 | `polygon2_3` |
| Main block 4 | `code_15` | 8453 | `polygon2_4` |

**Verification:** `grep -n 'fillColor = "gray"\|fillColor = "red"' main.py` now shows exactly 10 hits (2 per block × 5 blocks), all correct.

---

## Change 2 — Correctness Scoring Fix (`main.py`)

### Problem

Each test routine compared the key pressed directly against `CorrectAnswer` (which is `1` or `2` — a trial-type code, not a key name):

```python
if (key_resp.keys == str(CorrectAnswer)) or (key_resp.keys == CorrectAnswer):
    key_resp.corr = 1
else:
    key_resp.corr = 0
```

Because the key mapping is **inverted** (`CorrectAnswer==2` → press `"1"`), this scored every response backwards.

### Fix

```python
correct_key = '1' if CorrectAnswer == 2 else '2'
if key_resp.keys == correct_key:
    key_resp.corr = 1
else:
    key_resp.corr = 0
```

### Locations changed

| Block | Key response variable | Line (approx) |
|-------|-----------------------|---------------|
| Practice test | `key_resp_10` | 2461 |
| Main block 1 | `key_resp_2` | 3560 |
| Main block 2 | `key_resp_7` | 5230 |
| Main block 3 | `key_resp_8` | 6901 |
| Main block 4 | `key_resp_9` | 8572 |

**Verification:** `grep -n "correct_key" main.py` shows exactly 10 hits (the assignment + the comparison, ×5 blocks).

---

## Change 3 — New Interactive Script (`experiment_interactive.py`)

### Motivation

`main.py` is a 9 600-line PsychoPy builder export: opaque, hard to modify, and entirely passive (no participant-controlled pacing, no feedback, no clean output columns). `experiment_interactive.py` is a ~330-line hand-written replacement that is readable and interactive throughout.

### New features vs `main.py`

| Feature | `main.py` | `experiment_interactive.py` |
|---------|-----------|------------------------------|
| Participant info screen | GUI dialog | GUI dialog with validation (ID required) |
| Pacing | Automatic | Participant presses SPACE between every block |
| Mid-block breaks | None | Every 36 trials (configurable via `BREAK_EVERY`) |
| Practice feedback | None | "Correct!" / "Incorrect (correct: X)" / "Too slow!" after each trial |
| Quit handling | Escape exits silently | Escape → confirm dialog ("Q to quit or any key to continue") |
| Output CSV columns | Raw PsychoPy columns | Pre-computed, clearly named columns (see below) |

### Output CSV columns

| Column | Description |
|--------|-------------|
| `participant_id` | From info dialog |
| `session` | From info dialog |
| `block_number` | 0 = practice, 1–4 = main blocks |
| `trial_number` | 1-indexed within block |
| `study_string` | All 4 letters as a string, e.g. `"BDFK"` |
| `probe_letter` | Single letter shown at test, e.g. `"D"` |
| `trial_type` | `"target"` or `"lure"` |
| `circle_color` | `"gray"` or `"red"` |
| `correct_response` | `"1"` or `"2"` |
| `participant_response` | `"1"`, `"2"`, or `""` (no response) |
| `correct` | `True` / `False` |
| `reaction_time_ms` | RT in milliseconds (float), or `""` if no response |

### Timing parameters (same as `main.py`)

| Phase | Duration |
|-------|----------|
| Study string display | 2.0 s |
| Fixation cross | 0.95 s |
| Probe / test window | 3.0 s max |
| Feedback (practice only) | 0.5 s |

### Key constants (top of file — easy to edit)

```python
N_PRACTICE_TRIALS = 8
N_MAIN_TRIALS     = 144   # per block
N_MAIN_BLOCKS     = 4
BREAK_EVERY       = 36    # mid-block break interval
FEEDBACK_DURATION = 0.5   # seconds
```

### Sequence generation

Reuses the same `initialize_digit_deck` / `get_next_digit` / `get_least_used_digit` logic from `main.py`. Each block generates an independent balanced list of 144 target + lure trials (shuffled after generation), ensuring even distribution of letters across positions.

---

## Verification checklist

- [x] `grep "fillColor = \"gray\""` → 5 hits in `main.py` (one per block)
- [x] `grep "fillColor = \"red\""` → 5 hits in `main.py` (one per block)
- [x] `grep "correct_key"` → 10 hits in `main.py` (assignment + comparison × 5 blocks)
- [x] `python -c "import ast; ast.parse(open('main.py').read())"` — no syntax errors
- [x] `python -c "import ast; ast.parse(open('experiment_interactive.py').read())"` — no syntax errors
- [ ] Runtime: GRAY circle appears when letter IS in study set, RED when it is not
- [ ] Runtime: pressing `1` on a GRAY trial logs `corr=1`; pressing `2` logs `corr=0`
- [ ] Runtime: `experiment_interactive.py` shows interactive prompts and writes correct CSV columns
