#!/usr/bin/env python3
"""Consistency, format and leak checks for a ResearchPhO question paper and its solutions.

Reads the macros of the ResearchPhO templates:
  questions: \\problem{n}{title}{points}, \\question{label}{points}{text}
  solutions: \\problemsol{n}{title}{points}, \\soltitle{label}{points}{title}, \\marking{...}, \\appendixstart
Labels are keyed as "n.label" (e.g. 2.B.1); files without \\problem use the bare label.

Marking tags: a number in a \\marking line may be followed by (C) for a computation step or (M) for a modelling
step, e.g. "Energy change: 0.45 (M). Integer threshold: 0.3 (C)." Untagged lines stay valid. When any tag is
present, the modelling share of the tagged marks is reported per problem, with a warning below one half (S2, S3).

Figures (S4, S5): per problem, the figures and the questions are counted. Warnings when a problem introduction has no
figure, when a part has no figure and refers to none, when a problem has more than two questions per figure, when a
figure is never referred to by \\ref outside its own panel, and when a question that asks for a sketch, a drawing
or a plot refers to no figure. With --reader-gap: warnings when a problem has no \\hint or an introduction shorter
than 100 words.

Design (D1, D6, D7 of references/exemplars.md): per problem, the share of "show that" questions (warning above
one half), the estimation, scaling or open-modelling questions (warning at zero), a design commentary in the
solutions (warning when missing), and the hook reach stated in that commentary, for example
"Hook reach: used in A.4 and B.4; bridged in Parts C and D". Warnings when the reach is not stated, when it cites a
label that is not a question of the problem, when a part is neither used nor bridged, when fewer than two questions
use the hook, and when more parts are bridged than use it.

File names: the sources are named <topic>-question.tex and <topic>-sol.tex, the checklist <topic>-checklist.json or
.html, with one <topic> of letters and digits (warnings). The sources are deliverables and compile on their own:
warnings for \\input, \\include, \\includegraphics, a bibliography file and data files read by pgfplots.

Deliverables (--deliverables FOLDER): the folder is named <topic>_RPhO and holds exactly <topic>-question.pdf,
<topic>-question.tex, <topic>-sol.pdf, <topic>-sol.tex and <topic>-checklist.html; the two sources are identical to
the checked ones, the PDFs to those next to the checked sources, and the checklist page lists every scored question
with the same points (errors).

Usage:
  python3 check_booklets.py <topic>-question.tex <topic>-sol.tex [--total 30] [--problem-total 10]
                            [--checklist <topic>-checklist.json] [--deliverables <topic>_RPhO]
                            [--forbid PHRASE ...] [--allow-frames] [--reader-gap]

Exit code 1 if any ERROR is found. WARN lines need a human look.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path

DEFAULT_FORBIDDEN = ("this conversation", "/Users/", "C:\\", "TODO", "FIXME")
# research-status material belongs in the solution appendices, not in the question paper
STATUS_MARKERS = ("\\begin{greenbox}", "\\begin{redbox}", "\\origin{", "\\handoff{", "NOT ESTABLISHED",
                  "AVAILABLE ---", "OPEN ---", "ADDED MODEL", "GIVEN BOUND", "PICTURE ", "O-calc", "O-theory")
NUMBER = re.compile(r"(?<![\w.])(\d+\.\d+)(?![\w])")
# a marking number with an optional kind tag, (C) computation or (M) modelling; the tag closes its piece, so it
# is followed by punctuation or the end of the line ("0.45 (M)." but not the sub-part label in "0.3 (C) Check")
TAGGED_NUMBER = re.compile(r"(?<![\w.])(\d+\.\d+)(?![\w])(?:\s*\(([CM])\)(?=\s*(?:[.,;:]|$)))?")
TAG = re.compile(r"\(([CM])\)")
LABEL_AFTER = re.compile(r"\s+[A-Za-z]")
MODELLING_SHARE_MIN = 0.5
QUESTIONS_PER_FIGURE_MAX = 2.0
READER_GAP_INTRO_WORDS = 100
FIGURE_ENV = re.compile(r"\\begin\{(figpanel|figure)\}(.*?)\\end\{\1\}", re.S)
FIGURE_REF = re.compile(r"\\(?:ref|cref|Cref|autoref)\{([^}]*)\}")
SKETCH_WORDS = re.compile(r"\b(?:sketch|draw|plot)", re.I)
SHOW_THAT_SHARE_MAX = 0.5
SHOW_THAT = re.compile(r"\b(?:show|prove|verify|check|confirm)\s+that\b", re.I)
OPEN_MODELLING = re.compile(r"\b(?:estimat\w*|order[- ]of[- ]magnitude|scal(?:e|es|ing)\b|propose|suggest|devise|design)", re.I)
DESIGN_COMMENTARY = re.compile(r"design\s+commentary", re.I)
# D1: the hook reach, one sentence of the design commentary: "Hook reach: used in A.4 and B.4; bridged in Parts C and D"
HOOK_REACH = re.compile(r"hook\s+reach\b", re.I)
# the statement is one sentence: it ends at the next item of the commentary, at the end of the paragraph, or at a
# full stop outside round brackets that is followed by a capital letter or a command
HOOK_REACH_END = re.compile(r"\\(?:emph|textit|textbf)\{[^{}]*\}\s*:|\n\s*\n"
                            r"|\\(?:smallheading|soltitle|parttitle|problemsol)\b")
SENTENCE_END = re.compile(r"\.\s+(?=[A-Z\\])")
HOOK_BRIDGED = re.compile(r"\bbridg", re.I)
HOOK_USES_MIN = 2
REACH_LABEL = re.compile(r"(?<![\w.])(?:(\d+)\.)?([A-Z])\.(\d+)(?!\d)")
REACH_PARTS = re.compile(r"\bParts?\s+([A-Z]\b(?:\s*(?:,|to|--?-?|\u2013|\u2014)?\s*(?:and\s+|or\s+)?[A-Z]\b)*)")
REACH_TOKEN = re.compile(r"[A-Z]\b|\bto\b|--?-?|\u2013|\u2014")
# deliverable names: <topic>-question.tex, <topic>-sol.tex, <topic>-checklist.json/.html in <topic>_RPhO/
TOPIC = r"(?P<topic>[^\W_]+)"
NAME_QUESTION = re.compile(TOPIC + r"-question")
NAME_SOLUTIONS = re.compile(TOPIC + r"-sol")
NAME_CHECKLIST = re.compile(TOPIC + r"-checklist")
EXTERNAL_FILE = re.compile(r"\\(?:input|include|includegraphics|bibliography|addbibresource|import|subfile|"
                           r"verbatiminput|lstinputlisting|pgfplotstableread)\b"
                           r"|\btable\s*(?:\[[^\]]*\])?\s*\{[^{}]*\.(?:dat|csv|tsv|txt)\}")
GUIDE_BLOCK = re.compile(r'<script type="application/json" id="checklist-data">(.*?)</script>', re.S)


@dataclass(frozen=True)
class Item:
    key: str
    points: float
    text: str
    end: int


def strip_comments(tex: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", tex)


def body_of(tex: str) -> str:
    return tex.split("\\begin{document}", 1)[-1]


def group_end(tex: str, start: int) -> int:
    """Index just after the balanced {...} group that starts at tex[start] == '{'."""
    depth, pos = 0, start
    while pos < len(tex):
        char = tex[pos]
        if char == "\\":
            pos += 2
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return pos + 1
        pos += 1
    raise ValueError("unbalanced braces")


def items(body: str, problem_cmd: str, item_cmd: str) -> tuple[list[Item], dict[str, float]]:
    found, problems, current = [], {}, ""
    pattern = re.compile(r"\\(" + problem_cmd + "|" + item_cmd + r")\{([^}]*)\}(?=\{)")
    for match in pattern.finditer(body):
        second_end = group_end(body, match.end())
        second = body[match.end() + 1:second_end - 1]
        if second_end >= len(body) or body[second_end] != "{":
            continue
        third_end = group_end(body, second_end)
        third = body[second_end + 1:third_end - 1]
        if match.group(1) == problem_cmd:
            current = match.group(2).strip() + "."
            problems[match.group(2).strip()] = float(third)
            continue
        found.append(Item(current + match.group(2).strip(), float(second), third, third_end))
    return found, problems


def strip_math(text: str) -> str:
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    return re.sub(r"\$[^$]*\$", " ", text)


def marking_pieces(text: str) -> tuple[list[tuple[float, str]], int]:
    """Numbers outside math in one marking line, each with its tag 'C', 'M' or '' (untagged).

    Also returns the number of tags that do not directly follow a number."""
    plain = strip_math(text)
    matches = list(TAGGED_NUMBER.finditer(plain))
    pieces = [(float(m.group(1)), m.group(2) or "") for m in matches]
    used = {m.start(2) - 1 for m in matches if m.group(2)}
    # a (C)/(M) that opens a piece ("(C) Check: 0.4") is a sub-part label, not a misplaced tag
    stray = sum(1 for t in TAG.finditer(plain)
                if t.start() not in used and not LABEL_AFTER.match(plain, t.end()))
    return pieces, stray


def marking_sums(body: str, sol_items: list[Item]) -> tuple[list[str], dict[str, dict[str, float]]]:
    """Check that each question's marking numbers add up to its points; collect marks per tag."""
    notes, tagged = [], {}
    stop_all = body.find("\\appendixstart")
    stop_all = len(body) if stop_all < 0 else stop_all
    ordered = sorted(sol_items, key=lambda it: it.end)
    for index, item in enumerate(ordered):
        stop = ordered[index + 1].end if index + 1 < len(ordered) else stop_all
        segment = body[item.end:stop]
        total, found, by_tag = 0.0, False, {"C": 0.0, "M": 0.0, "": 0.0}
        for match in re.finditer(r"\\marking\{", segment):
            found = True
            text = segment[match.end():group_end(segment, match.end() - 1) - 1]
            pieces, stray = marking_pieces(text)
            for value, tag in pieces:
                total += value
                by_tag[tag] += value
            if stray:
                notes.append(f"WARN  {item.key}: {stray} (C)/(M) tag(s) not directly after a marking number")
        tagged[item.key] = by_tag
        if not found:
            notes.append(f"WARN  {item.key}: no \\marking line")
        elif abs(total - item.points) > 1e-6:
            notes.append(f"WARN  {item.key}: marking numbers sum to {total:g}, points are {item.points:g}")
    return notes, tagged


def modelling_share(tagged: dict[str, dict[str, float]], numbered: bool) -> tuple[list[str], list[str]]:
    """Standards S2/S3: per problem, the share of tagged marks that go to modelling steps.

    Keys are "n.label" when the solutions use \\problemsol (numbered), else the bare label of one problem."""
    if not any(by_tag["C"] or by_tag["M"] for by_tag in tagged.values()):
        return [], []
    sums: dict[str, dict[str, float]] = {}
    for key, by_tag in tagged.items():
        number = key.split(".", 1)[0] if numbered else "1"
        acc = sums.setdefault(number, {"C": 0.0, "M": 0.0, "": 0.0})
        for tag, value in by_tag.items():
            acc[tag] += value
    report, notes = ["marking tags: (M) modelling, (C) computation"], []
    for number in sorted(sums, key=lambda n: (len(n), n)):
        acc = sums[number]
        tagged_total = acc["C"] + acc["M"]
        if not tagged_total:
            report.append(f"  problem {number}: no tags ({acc['']:g} pt untagged)")
            continue
        share = acc["M"] / tagged_total
        report.append(f"  problem {number}: M {acc['M']:.2f}, C {acc['C']:.2f}, untagged {acc['']:.2f} pt"
                      f" -> modelling {share:.0%} of tagged marks")
        if share < MODELLING_SHARE_MIN - 1e-9:
            notes.append(f"WARN  problem {number}: modelling share {share:.0%} of tagged marks is below one half"
                         " (standards S2, S3)")
    return report, notes


def guide_checks(path: Path, q_points: dict[str, float]) -> tuple[str, list[str]]:
    """The checklist (its page or its JSON) lists every scored question once, with the same points."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return "", [f"ERROR checklist {path}: cannot read ({exc})"]
    if path.suffix.lower() in (".html", ".htm"):
        block = GUIDE_BLOCK.search(text)
        if not block:
            return "", [f"ERROR checklist {path.name}: no checklist-data block"]
        text = block.group(1).replace("<\\/", "</")
    try:
        data = json.loads(text)
    except ValueError as exc:
        return "", [f"ERROR checklist {path.name}: invalid JSON ({exc})"]
    if not isinstance(data, dict):
        return "", [f"ERROR checklist {path.name}: not a JSON object"]
    items = data.get("items") if isinstance(data.get("items"), dict) else {}
    groups = data.get("groups") if isinstance(data.get("groups"), list) else []
    # only exam nodes are questions; a research segment (kind "research") carries the open links
    nodes = [node for group in groups if isinstance(group, dict) and isinstance(group.get("nodes"), list)
             and group.get("kind", "exam") == "exam" for node in group["nodes"]]
    notes, g_points, used = [], {}, set()
    for node in nodes:
        label = node.get("label") if isinstance(node, dict) else None
        if not isinstance(label, str):
            notes.append("ERROR checklist: a node without a text label")
            continue
        if label in g_points:
            notes.append(f"ERROR checklist: label {label} appears twice")
        points = node.get("points")
        valid = isinstance(points, (int, float)) and not isinstance(points, bool) and math.isfinite(points)
        g_points[label] = points if valid else None
        needs = node.get("needs", [])
        if not isinstance(needs, list):
            notes.append(f"ERROR checklist {label}: 'needs' is not a list")
            continue
        for item_id in needs:
            if not isinstance(item_id, str) or not isinstance(items.get(item_id), dict):
                notes.append(f"ERROR checklist {label}: unknown item {item_id!r}")
            else:
                used.add(item_id)
    for key in sorted(set(q_points) | set(g_points)):
        if key not in g_points:
            notes.append(f"ERROR checklist: no entry for question {key}")
        elif key not in q_points:
            notes.append(f"ERROR checklist: {key} is not a question of the paper")
        elif g_points[key] is None or abs(g_points[key] - q_points[key]) > 1e-9:
            notes.append(f"ERROR checklist {key}: points {node_points(g_points[key])}, question paper has "
                         f"{q_points[key]:g}")
    counts: dict[str, int] = {}
    for item_id in used:
        category = str(items[item_id].get("category"))
        counts[category] = counts.get(category, 0) + 1
    detail = ", ".join(f"{n} {c}" for c, n in sorted(counts.items()))
    return f"checklist: {len(g_points)} questions; items: {detail or 'none'}", notes


def node_points(value: object) -> str:
    return "missing or invalid" if value is None else f"{value:g}"


def boxed_answers(body: str) -> list[str]:
    answers = []
    for match in re.finditer(r"\\boxed\{", body):
        try:
            answers.append(body[match.end():group_end(body, match.end() - 1) - 1])
        except ValueError:
            continue
    return answers


def leak_checks(questions: str, sol: str) -> list[str]:
    notes, q_squashed = [], re.sub(r"\s+", "", questions)
    for answer in boxed_answers(sol):
        compact = re.sub(r"\s+", "", answer).rstrip(".,")
        if len(compact) >= 8 and compact in q_squashed:
            notes.append(f"WARN  boxed answer appears in question paper (fine if it is a 'prove that' target): {answer.strip()[:60]}")
        for number in NUMBER.findall(answer):
            digits = number.replace(".", "").lstrip("0")
            if len(digits) >= 3 and re.search(r"(?<![\d.])" + re.escape(number) + r"(?![\d])", questions):
                notes.append(f"WARN  number {number} from a boxed answer appears in question paper")
    return sorted(set(notes))


def problem_structure(body: str) -> list[str]:
    """Standards S3/S4: each problem has an introduction that asks the paper's question and a Useful information list."""
    notes = []
    starts = [(m.start(), m.group(1)) for m in re.finditer(r"\\problem\{([^}]*)\}", body)]
    for index, (start, number) in enumerate(starts):
        stop = starts[index + 1][0] if index + 1 < len(starts) else len(body)
        chunk = body[start:stop]
        first_part = chunk.find("\\parttitle")
        intro = chunk[:first_part if first_part > 0 else len(chunk)]
        prose = re.sub(r"\$[^$]*\$|\\\[.*?\\\]|\\[a-zA-Z]+|[{}]", " ", intro, flags=re.S)
        if len(prose.split()) < 60:
            notes.append(f"WARN  problem {number}: introduction shorter than 60 words before Part A")
        if "?" not in prose:
            notes.append(f"WARN  problem {number}: introduction states no question (end it with the question the paper answers)")
        if "Useful information" not in chunk:
            notes.append(f"WARN  problem {number}: no 'Useful information' list")
        if re.search(r"\\figtext\{[^}]*\basks\b", chunk):
            notes.append(f"WARN  problem {number}: a figure caption explains what is asked; keep captions descriptive")
    return notes


def prose_words(text: str) -> int:
    return len(re.sub(r"\$[^$]*\$|\\\[.*?\\\]|\\[a-zA-Z]+|[{}]", " ", text, flags=re.S).split())


def figure_checks(body: str, reader_gap: bool) -> tuple[list[str], list[str]]:
    """Standards S4/S5: figure coverage and figure references in the question paper; hints in reader-gap mode."""
    report, notes = ["figures:"], []
    panels = [(m.start(), m.end(), re.findall(r"\\label\{([^}]*)\}", m.group(2))) for m in FIGURE_ENV.finditer(body)]
    figure_labels = {label for _, _, labels in panels for label in labels}
    refs = [(m.start(), m.group(1)) for m in FIGURE_REF.finditer(body)]
    for start, end, labels in panels:
        for label in labels:
            if not any(name == label and not start <= pos < end for pos, name in refs):
                notes.append(f"WARN  figure '{label}' is never referred to in the text (add Fig.~\\ref{{{label}}} where it is first used)")
    starts = [(m.start(), m.group(1).strip()) for m in re.finditer(r"\\problem\{([^}]*)\}", body)] or [(0, "1")]
    for index, (start, number) in enumerate(starts):
        stop = starts[index + 1][0] if index + 1 < len(starts) else len(body)
        chunk = body[start:stop]
        questions, _ = items(chunk, "problem", "question")
        n_fig = len(FIGURE_ENV.findall(chunk))
        report.append(f"  problem {number}: {n_fig} figure(s) for {len(questions)} question(s)")
        if questions and (n_fig == 0 or len(questions) / n_fig > QUESTIONS_PER_FIGURE_MAX + 1e-9):
            notes.append(f"WARN  problem {number}: {n_fig} figure(s) for {len(questions)} questions; aim for at most "
                         f"{QUESTIONS_PER_FIGURE_MAX:g} questions per figure (set-up, levels, data, templates)")
        parts = [(m.start(), m.group(1).strip()) for m in re.finditer(r"\\parttitle\{([^}]*)\}", chunk)]
        intro = chunk[:parts[0][0]] if parts else chunk
        if not FIGURE_ENV.search(intro):
            notes.append(f"WARN  problem {number}: no figure in the introduction (show the set-up or the apparatus)")
        for p_index, (p_start, part) in enumerate(parts):
            p_text = chunk[p_start:parts[p_index + 1][0] if p_index + 1 < len(parts) else len(chunk)]
            if not FIGURE_ENV.search(p_text) and not set(FIGURE_REF.findall(p_text)) & figure_labels:
                notes.append(f"WARN  problem {number}, part {part}: no figure and no reference to one (does it bring "
                             "in a new set-up, level scheme, measurement or data?)")
        for question in questions:
            if SKETCH_WORDS.search(strip_math(question.text)) and not FIGURE_REF.search(question.text):
                notes.append(f"WARN  {question.key}: asks for a sketch, a drawing or a plot but refers to no figure "
                             "(give a template: empty axes or labelled points)")
        if reader_gap:
            if "\\hint{" not in chunk:
                notes.append(f"WARN  problem {number}: no \\hint (reader gap: give at least one per problem)")
            if prose_words(intro) < READER_GAP_INTRO_WORDS:
                notes.append(f"WARN  problem {number}: introduction shorter than {READER_GAP_INTRO_WORDS} words "
                             "(reader gap: add a background paragraph)")
    return report, notes


def part_letters(text: str) -> set[str]:
    """Part letters named in a text: "Part C", "Parts A and B", "Parts B, C and D", "Parts A--C", "Parts A to C"."""
    found: set[str] = set()
    for match in REACH_PARTS.finditer(text):
        previous, in_range = "", False
        for token in REACH_TOKEN.findall(match.group(1)):
            if len(token) == 1 and token.isupper():
                if in_range and previous:
                    found.update(chr(code) for code in range(ord(previous), ord(token) + 1))
                found.add(token)
                previous, in_range = token, False
            else:
                in_range = True
    return found


def without_parentheses(text: str) -> str:
    """The text without its remarks in round brackets, which explain a relation and may mention other parts."""
    previous = None
    while previous != text:
        previous, text = text, re.sub(r"\([^()]*\)", " ", text)
    return text


def in_parentheses(text: str, position: int) -> bool:
    """True when the position lies inside a remark in round brackets."""
    return text.count("(", 0, position) > text.count(")", 0, position)


def reach_statement(text: str) -> str:
    """The hook-reach statement at the start of a text: one sentence. A full stop inside round brackets does not
    end it, so a remark may say "(cf. Fig. 1.2)"."""
    end = HOOK_REACH_END.search(text)
    text = text[:end.start()] if end else text
    for stop in SENTENCE_END.finditer(text):
        if not in_parentheses(text, stop.start()):
            return text[:stop.start()]
    return text


def hook_reach(commentary: str, number: str, labels: set[str], parts: list[str]) -> tuple[str, list[str]]:
    """D1: the hook reach stated in a problem's design commentary, checked against its questions and parts.

    The statement runs from "Hook reach" to the end of its sentence or to the next item of the commentary. Before
    the word "bridged" it cites the questions that use the hook (their parts count as used); after it, the parts that
    are only bridged to the hook. Remarks stand in round brackets. Part letters inside them are not counted
    ("(the field of Part D)" names no reach), and the word "bridged" inside them does not divide the statement.
    labels are the question labels of the problem without its number ("A.4"); parts are its part letters."""
    found = HOOK_REACH.search(commentary)
    if not found:
        return "not stated", [f"WARN  problem {number}: the design commentary states no hook reach "
                              "(D1; write 'Hook reach: used in A.1 and B.2; bridged in Part C')"]
    statement = reach_statement(strip_math(commentary[found.end():])).replace("~", " ")
    cut = next((word for word in HOOK_BRIDGED.finditer(statement) if not in_parentheses(statement, word.start())), None)
    used_text, bridged_text = (statement[:cut.start()], statement[cut.start():]) if cut else (statement, "")
    notes: list[str] = []

    def cited(text: str) -> set[str]:
        good = set()
        for prefix, letter, digits in REACH_LABEL.findall(text):
            label = f"{letter}.{digits}"
            if (prefix and prefix != number) or label not in labels:
                notes.append(f"WARN  problem {number}: the hook reach cites {prefix + '.' if prefix else ''}{label}, "
                             "which is not a question of this problem")
            else:
                good.add(label)
        return good

    used = cited(used_text)
    used_parts = {label.split(".")[0] for label in used} | part_letters(without_parentheses(used_text))
    if re.search(r"\b(?:all|every)\s+(?:the\s+)?parts?\b", used_text, re.I):
        used_parts |= set(parts)
    cited(bridged_text)  # labels after "bridged" are checked; only those outside round brackets name a part
    bridged_plain = without_parentheses(bridged_text)
    bridged_parts = ({letter for _, letter, _ in REACH_LABEL.findall(bridged_plain)} | part_letters(bridged_plain))
    bridged_parts -= used_parts
    for part in parts:
        if part not in used_parts and part not in bridged_parts:
            notes.append(f"WARN  problem {number}, part {part}: the hook reach names it neither as used nor as "
                         "bridged (D1: a part uses the hook or opens with a bridge sentence)")
    unknown = sorted((used_parts | bridged_parts) - set(parts)) if parts else []
    if unknown:
        notes.append(f"WARN  problem {number}: the hook reach names part(s) {', '.join(unknown)}, which the problem "
                     "does not have")
    if len(used) < HOOK_USES_MIN:
        notes.append(f"WARN  problem {number}: {len(used)} question(s) cited as using the hook; a hook that fewer than "
                     f"{HOOK_USES_MIN} questions use is decoration (D1)")
    if len(bridged_parts) > len(used_parts):
        notes.append(f"WARN  problem {number}: {len(bridged_parts)} part(s) are bridged and {len(used_parts)} use the "
                     "hook; choose a hook that is closer to the problem (D1)")
    summary = f"used in {len(used)} question(s), part(s) {', '.join(sorted(used_parts)) or 'none'}"
    if bridged_parts:
        summary += f", bridged {', '.join(sorted(bridged_parts))}"
    return summary, list(dict.fromkeys(notes))


def design_checks(q_body: str, s_body: str) -> tuple[list[str], list[str]]:
    """D1/D6/D7: show-that share, open-modelling questions, design commentary and its hook reach per problem."""
    report, notes = ["design:"], []
    q_starts = [(m.start(), m.group(1).strip()) for m in re.finditer(r"\\problem\{([^}]*)\}", q_body)] or [(0, "1")]
    s_body = s_body.split("\\appendixstart")[0]
    s_starts = [(m.start(), m.group(1).strip()) for m in re.finditer(r"\\problemsol\{([^}]*)\}", s_body)] or [(0, "1")]
    s_chunks = {number: s_body[start:s_starts[i + 1][0] if i + 1 < len(s_starts) else len(s_body)]
                for i, (start, number) in enumerate(s_starts)}
    for index, (start, number) in enumerate(q_starts):
        chunk = q_body[start:q_starts[index + 1][0] if index + 1 < len(q_starts) else len(q_body)]
        questions, _ = items(chunk, "problem", "question")
        texts = [strip_math(question.text) for question in questions]
        n_show = sum(1 for text in texts if SHOW_THAT.search(text))
        n_open = sum(1 for text in texts if OPEN_MODELLING.search(text))
        s_chunk = s_chunks.get(number, "")
        headings = list(DESIGN_COMMENTARY.finditer(s_chunk))
        commentary = bool(headings)
        reach, reach_notes = "", []
        if commentary:
            labels = {q.key.split(".", 1)[1] if q.key.startswith(number + ".") else q.key for q in questions}
            parts = [m.group(1).strip() for m in re.finditer(r"\\parttitle\{([^}]*)\}", chunk)]
            reach, reach_notes = hook_reach(s_chunk[headings[-1].end():], number, labels, parts)
        report.append(f"  problem {number}: {n_show}/{len(texts)} show-that, {n_open} estimation or open-modelling, "
                      f"design commentary {'yes' if commentary else 'no'}" + (f", hook reach: {reach}" if reach else ""))
        if texts and n_show / len(texts) > SHOW_THAT_SHARE_MAX + 1e-9:
            notes.append(f"WARN  problem {number}: {n_show} of {len(texts)} questions say 'show that'; let the reader model "
                         "(D6: at most half)")
        if texts and n_open == 0:
            notes.append(f"WARN  problem {number}: no estimation, scaling or open-modelling question (D6)")
        if not commentary:
            notes.append(f"WARN  problem {number}: no design commentary in the solutions (D7)")
        notes += reach_notes
    return report, notes


def name_checks(questions: Path, solutions: Path, checklist: Path | None) -> tuple[str | None, list[str]]:
    """Deliverable names: <topic>-question.tex, <topic>-sol.tex, <topic>-checklist.json or .html, with one topic.

    Returns the topic, or None when the two sources do not share one."""
    q_name, s_name = NAME_QUESTION.fullmatch(questions.stem), NAME_SOLUTIONS.fullmatch(solutions.stem)
    if not q_name or not s_name or q_name.group("topic") != s_name.group("topic"):
        return None, [f"WARN  file names {questions.name} and {solutions.name}: name the sources <topic>-question.tex "
                      "and <topic>-sol.tex, with one <topic> of letters and digits (MultiBandPumps-question.tex)"]
    topic = q_name.group("topic")
    notes = []
    if checklist is not None:
        c_name = NAME_CHECKLIST.fullmatch(checklist.stem)
        if not c_name or c_name.group("topic") != topic:
            notes.append(f"WARN  file name {checklist.name}: name the checklist {topic}-checklist.json "
                         f"(its page: {topic}-checklist.html)")
    return topic, notes


def external_files(name: str, tex: str) -> list[str]:
    """The sources are deliverables: each compiles on its own, without other local files."""
    commands = sorted({match.group(0).split("{")[0].split("[")[0].strip() for match in EXTERNAL_FILE.finditer(tex)})
    return [f"WARN  {name}: {command} reads another file; the source is a deliverable and must compile on its own"
            for command in commands]


def deliverable_checks(folder: Path, questions: Path, solutions: Path, topic: str | None,
                       q_points: dict[str, float]) -> tuple[str, list[str]]:
    """The folder <topic>_RPhO holds the five deliverables and nothing else, identical to the checked files."""
    if not folder.is_dir():
        return "", [f"ERROR deliverables: {folder} is not a folder"]
    if topic is None:
        return "", ["ERROR deliverables: name the sources <topic>-question.tex and <topic>-sol.tex first"]
    notes = []
    folder_name = folder.resolve().name
    if folder_name != f"{topic}_RPhO":
        notes.append(f"ERROR deliverables: the folder is named {folder_name}, expected {topic}_RPhO")
    expected = [f"{topic}-question.pdf", f"{topic}-question.tex", f"{topic}-sol.pdf", f"{topic}-sol.tex",
                f"{topic}-checklist.html"]
    present = sorted(entry.name for entry in folder.iterdir() if not entry.name.startswith("."))
    notes += [f"ERROR deliverables: {name} is missing" for name in expected if name not in present]
    notes += [f"ERROR deliverables: {name} does not belong in {topic}_RPhO (five files, nothing else)"
              for name in present if name not in expected]
    for source in (questions, solutions):
        in_place = source.resolve().parent == folder.resolve()
        pdf = source.with_suffix(".pdf")
        for built, kind in ((source, "the checked source"), (pdf, f"{pdf.name} next to the checked source")):
            copy = folder / built.name
            if not copy.is_file() or in_place:
                continue
            if not built.is_file():
                notes.append(f"WARN  deliverables: no {built.name} next to the checked source; compile there, then copy")
            elif copy.read_bytes() != built.read_bytes():
                notes.append(f"ERROR deliverables: {copy.name} differs from {kind}; copy it again")
        if not in_place and pdf.is_file() and pdf.stat().st_mtime < source.stat().st_mtime:
            notes.append(f"WARN  {pdf.name} is older than {source.name}: compile twice, then copy both")
    page = folder / f"{topic}-checklist.html"
    if page.is_file():
        notes += [note.replace("checklist", "deliverables: checklist", 1) for note in guide_checks(page, q_points)[1]]
    state = "differ from the checked files" if any(note.startswith("ERROR") for note in notes) else "as checked"
    return f"deliverables: {folder_name}, {len(present)} file(s), {state}", notes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("questions", type=Path)
    parser.add_argument("solutions", type=Path)
    parser.add_argument("--checklist", "--guide", dest="guide", type=Path,
                        help="checklist JSON (or its HTML page) to cross-check question labels and points")
    parser.add_argument("--total", type=float, help="expected total points")
    parser.add_argument("--problem-total", type=float, help="expected points of every problem (IPhO/APhO: 10)")
    parser.add_argument("--forbid", action="append", default=[], help="extra phrase that must not appear in questions")
    parser.add_argument("--allow-frames", action="store_true", help="do not flag status frames in the question paper")
    parser.add_argument("--reader-gap", action="store_true",
                        help="the sources assume more than the reader knows: require hints and background paragraphs")
    parser.add_argument("--deliverables", type=Path, metavar="FOLDER",
                        help="the deliverable folder <topic>_RPhO: five files, identical to the checked ones")
    args = parser.parse_args()

    q_tex = strip_comments(args.questions.read_text(encoding="utf-8"))
    s_tex = strip_comments(args.solutions.read_text(encoding="utf-8"))
    q_body, s_body = body_of(q_tex), body_of(s_tex)
    q_items, q_problems = items(q_body, "problem", "question")
    s_items, s_problems = items(s_body, "problemsol", "soltitle")
    notes: list[str] = []

    q_points = {it.key: it.points for it in q_items}
    s_points = {it.key: it.points for it in s_items}
    for key in sorted(set(q_points) | set(s_points)):
        if key not in s_points:
            notes.append(f"ERROR {key}: no answer in solution booklet")
        elif key not in q_points:
            notes.append(f"ERROR {key}: answer without question")
        elif abs(q_points[key] - s_points[key]) > 1e-9:
            notes.append(f"ERROR {key}: {q_points[key]:g} pt in questions, {s_points[key]:g} pt in solutions")
    if len(q_points) != len(q_items):
        notes.append("ERROR duplicate question label inside one problem")
    total = sum(q_points.values())
    if args.total is not None and abs(total - args.total) > 1e-6:
        notes.append(f"ERROR total points {total:g}, expected {args.total:g}")
    for number, declared in q_problems.items():
        got = sum(v for k, v in q_points.items() if k.startswith(number + "."))
        if abs(got - declared) > 1e-6:
            notes.append(f"ERROR problem {number}: questions add to {got:g}, title says {declared:g}")
        if args.problem_total is not None and abs(declared - args.problem_total) > 1e-6:
            notes.append(f"ERROR problem {number}: {declared:g} points, expected {args.problem_total:g}")

    notes += problem_structure(q_body)
    figure_report, figure_notes = figure_checks(q_body, args.reader_gap)
    notes += figure_notes
    design_report, design_notes = design_checks(q_body, s_body)
    notes += design_notes
    sum_notes, tagged = marking_sums(s_body, s_items)
    notes += sum_notes
    share_report, share_notes = modelling_share(tagged, bool(s_problems))
    notes += share_notes
    guide_info = ""
    if args.guide:
        guide_info, guide_notes = guide_checks(args.guide, q_points)
        notes += guide_notes
    notes += leak_checks(q_body, s_body)
    for phrase in list(DEFAULT_FORBIDDEN) + args.forbid:
        if phrase in q_body:
            notes.append(f"ERROR forbidden text in question paper: {phrase!r}")
    for name in sorted(set(re.findall(r"[\w./-]+\.(?:md|ipynb|docx)\b", q_body))):
        notes.append(f"ERROR file name in question paper: {name}")
    if not args.allow_frames:
        for marker in STATUS_MARKERS:
            if marker in q_body:
                notes.append(f"ERROR research-status material in question paper ({marker.strip()}): move it to a solution appendix")
    topic, name_notes = name_checks(args.questions, args.solutions, args.guide)
    notes += name_notes + external_files(args.questions.name, q_tex) + external_files(args.solutions.name, s_tex)
    deliver_info = ""
    if args.deliverables:
        deliver_info, deliver_notes = deliverable_checks(args.deliverables, args.questions, args.solutions, topic,
                                                         q_points)
        notes += deliver_notes

    print(f"questions: {len(q_items)} scored items in {len(q_problems) or 1} problem(s), {total:g} points; "
          f"solutions: {len(s_items)} answers")
    for line in share_report + figure_report + design_report + [info for info in (guide_info, deliver_info) if info]:
        print(line)
    for line in notes:
        print(line)
    errors = sum(line.startswith("ERROR") for line in notes)
    print(f"{errors} error(s), {len(notes) - errors} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
