# ResearchPhO: learn papers from outside your field by solving them

**Version 1.5.0** (6 December 2026). See the [changelog](CHANGELOG.md).

A [Claude Code](https://claude.com/claude-code) skill. Give it a few papers from a field that is not yours. It turns
the papers themselves into a physics-olympiad theory exam written to the standards of the International Physics
Olympiad (IPhO), the Asian Physics Olympiad (APhO) and the Pan Pearl River Delta Physics Olympiad (PanPhO), for an
undergraduate who knows the four core physics courses. You get the questions and the solutions, each as PDF and
LaTeX source, and a checklist that shows what each question needs and which research problems are still open.

## Why an olympiad exam

**Olympiad standards fit the task.** An IPhO/APhO/PanPhO problem expects the student to model and solve an unfamiliar
situation independently. The same standards forbid two kinds of obstacle: mathematics beyond what the student has,
and text that does not say enough. A concept outside the syllabus may appear only if the problem explains it "in
terms of topics in the Syllabus" (IPhO syllabus).

**Papers from another field are hard mostly because of language.** "Flavor", "horizontal generator", "Wilson loop",
"prethermal": such words often name physics the reader already knows under another name. Not understanding the
words does not mean not knowing the physics. The exam translates the language into standard physics.

**Solving the exam shows what each paper answers.** Every problem states the question its paper asks and leads,
step by step, to the paper's answer. The appendices of the solutions then show what is established, what is
assumed, and what is still open.

## What you get

One folder, `<topic>_RPhO/`, with five files and nothing else. `<topic>` is the short title of the main source in
CamelCase (for example `QFTExercisesH1H2`); every file name starts with it, so files from several exams never
collide.

| File | Content |
| --- | --- |
| `<topic>-question.pdf` | General instructions; three independent problems of 10 points (30 points, 5 hours). Each problem: an introduction that ends with the question the paper answers, figures, given data, "Useful information", and parts A, B, ... with boxed subquestions and their points. |
| `<topic>-sol.pdf` | Answers and a marking scheme in which every number is tagged (M) modelling or (C) computation, with more than half of each problem in (M); answer figures; appendices: A paper map (what each paper answers, language map, chain of objects, open links), B source, scope and open conditions of each question, C available and missing results, D teacher notes, E toolbox (the smallest worked example of every tool the question paper states). |
| `<topic>-checklist.html` | One page. The exam runs down the middle, question by question. Beside each question: the computation tools (blue) and modelling ideas (orange) it needs beyond the four core courses, each with a title, a short note and a linked reference. The line ends with the research problems the papers leave open: O-calc links (a calculation is missing, amber) and O-theory links (new theory is needed, red). Tick items as you master them; progress per category and per problem; works offline, on a phone, in light and dark. |
| `<topic>-question.tex`, `<topic>-sol.tex` | The LaTeX sources of the two booklets: one self-contained file each, so that you can correct, translate or extend a booklet and compile it again with pdflatex. |

Scripts, data and logs stay in a separate working folder. A quick version has one problem of 10 points.

## Olympiad standards built in

| # | Standard (source) | ResearchPhO rule | Checked by |
| --- | --- | --- | --- |
| S1 | Three theory problems, 30 marks, 5 hours (IPhO, APhO statutes) | three independent 10-point problems, 3-5 parts each | template, checker |
| S2 | Test creativity and understanding of physics, not mathematical virtuosity (IPhO syllabus) | modelling questions in every problem; more than half of each problem's marks are (M) | (M)/(C) marking tags, checker |
| S3 | Standard mathematics, no extensive numerical calculation; few marks for manipulation; partial credit for approximations (statutes, syllabus) | only mathematics the reader has; anything else stated in one line under "Useful information" and worked in the toolbox appendix | cold read, trial solve |
| S4 | Non-syllabus concepts explained in syllabus terms; concise texts (IPhO syllabus) | language map: standard words first, the paper's term in parentheses; every term and symbol defined in the text | cold read |
| S5 | Context and data before each question; boxed subquestions with points; itemized marking (IPhO/APhO booklets) | LaTeX templates; marking lines add up to the points; answers on plain sheets, labelled by question | checker |
| S6 | Research topics (PanPhO comprehensive test; IPhO 2016 LHC problem) | the papers are the problem source | workflow |
| S7 | Independent problems; one master text for translation (APhO) | each problem restates its model; fixed symbols and labels | cold read |
| S8 | Moderation by an international board (IPhO/APhO) | scripts, a cold read and a trial solve by fresh agents, independent recomputation and sign checks; expert review when it matters | workflow |

## How the agent works

1. Writes, for each paper, the question it answers and its answer, in one sentence each.
2. Makes a language map: for each term of the paper, the physical process it names, the familiar equivalent the
   reader already knows, and how it is computed or measured. Terms with no familiar equivalent are marked as new
   concepts, and a question teaches each of them.
3. Maps the papers as a chain of objects from the model to the measured quantity, and splits it into three problems.
   Each open link is labelled O-calc (existing theory is enough; a calculation is missing) or O-theory (the closest
   existing theory needs a hypothesis that fails here).
4. Writes questions of nine types: modelling, bookkeeping, exact identity, solvable toy model, counterexample, bound
   chain, data interpretation, decision rule, synthesis.
5. Writes each introduction and its "Useful information", and runs a cold read: a fresh agent lists undefined terms,
   steps blocked by mathematics, the question it thinks the paper answers, and what each part has to do with the
   story of the introduction. The story hook reaches every part: a part uses the hook's object or opens with a
   sentence that says how its own object is related to it.
6. Draws set-up figures (never answers), writes the solutions with a tagged marking scheme, moves all research
   context to the appendices, and works the toolbox appendix.
7. Writes the checklist: per question, the tools and ideas beyond the four core courses, with linked references;
   then the open research links.
8. Verifies: labels, points per problem, marking sums, the modelling share, the hook reach, checklist labels, answer
   leaks, research notes in the question paper, problem structure, file names, internal paths; a script for every
   derivable answer; independent sign checks; a trial solve by a fresh agent at the reader's level; a look at every
   rendered page.
9. Delivers the five files in `<topic>_RPhO/` and checks the folder against the checked sources.

The agent asks only what it cannot infer. Defaults: the reader is an undergraduate who knows the four core physics
courses (classical mechanics, electromagnetism, quantum mechanics, thermal and statistical physics); a full exam; the
user's language; unpublished material stays out of public versions. While you solve, you can ask the agent for a
hint at any step.

## Install

```bash
git clone https://github.com/DarrenWongKaWa/ResearchPhO.git
mkdir -p ~/.claude/skills
ln -sfn "$(pwd)/ResearchPhO/researchpho" ~/.claude/skills/researchpho
```

Or copy the folder instead of linking it. The LaTeX templates need TeX Live 2023 or newer (tikz, pgfplots, tcolorbox,
newtxmath, dsfont). The scripts need Python 3.10+; `render_sheets.py` also needs `pymupdf` and `pillow`. The checklist
is one HTML file that opens in any current browser.

## Use

In Claude Code, attach or name the papers and ask, for example:

- "Use ResearchPhO: I want to understand these three papers on Y."
- "ResearchPhO quick version: one 10-point problem from this paper."
- "Turn my proposal into a ResearchPhO exam and give me the available/missing register."
- "Audit this exam against the ResearchPhO standards."

## Worked examples

Both examples were built with earlier versions. They keep the file names of those versions (`questions.pdf`,
`solutions.pdf`, `checklist.html`, with the sources in a separate folder) and have no design commentary.

1. [`examples/MultiBandFractionalThoulessPumps_RPhO`](examples/MultiBandFractionalThoulessPumps_RPhO/): *How long can
   a two-cycle quantum conveyor operate?* Built from [arXiv:2504.09338](https://arxiv.org/abs/2504.09338)
   (multi-band fractional Thouless pumps) and [arXiv:2608.06777](https://arxiv.org/abs/2608.06777) (projectors on
   the Grassmannian). Three problems, 18 questions, 30 points; questions 14 pages, solutions 28 pages; a checklist
   with 11 computation tools, 18 modelling ideas, 2 O-calc and 4 O-theory links. Its sources are in
   [`examples/mb1-fractional-pump`](examples/mb1-fractional-pump/).
2. [`examples/DisorderInducedNonlinearHallEffect_RPhO`](examples/DisorderInducedNonlinearHallEffect_RPhO/): *How
   does disorder enter a model, a Hall current and a pump?* Built from the anomalous-Hall review
   ([Rev. Mod. Phys. 82, 1539](https://doi.org/10.1103/RevModPhys.82.1539)), disorder-induced nonlinear Hall
   transport ([Nat. Commun. 10, 3047](https://doi.org/10.1038/s41467-019-10941-3)), average-symmetry topology in
   disordered quantum simulators ([Nat. Phys. 22, 1534](https://www.nature.com/articles/s41567-026-03459-1)) and
   the fractional pump with the Niu–Thouless invariant ([arXiv:2504.09338](https://arxiv.org/abs/2504.09338)).
   Three problems, 33 questions, 30 points; questions 18 pages, solutions 24 pages; a checklist with 15 computation
   tools, 31 modelling ideas, 4 O-calc and 5 O-theory links. Its sources are in
   [`examples/disorder-hall-pump`](examples/disorder-hall-pump/).

## Limits

- The quality of an exam depends on how well the agent understands the papers. The skill fixes the format and the
  checks; it cannot guarantee correct physics. Recompute every derivable answer by script, check every sign
  independently, and ask an expert of the field to review an exam that matters.
- Theory only; there is no experimental exam.
- A full 30-point exam is a large piece of work. For a first look at a field, start with the quick version.

## Contents

```
researchpho/                        the skill (link or copy this folder to ~/.claude/skills/)
  SKILL.md                          entry point: deliverables, standards S1-S8, workflow, pitfalls
  references/olympiad_formats.md    IPhO, APhO, PanPhO comprehensive test: rules and sources
  references/question_design.md     what the paper answers, language map, chain, archetypes, maths budget
  references/booklet_layout.md      deliverable folder, booklets, toolbox, checklist schema
  references/verification.md        checker, cold read, trial solve, answer scripts, rendering, leaks
  references/proposal_mode.md       proposal -> chain -> register -> synthesis question
  references/tutor_mode.md          helping a reader while they solve
  references/textbook_sources.md    textbooks and lecture notes as sources
  references/exemplars.md           design principles D1-D7, hook reach, exemplar IPhO/APhO problems
  references/case_study_mb1.md      how the worked example was built, revision by revision
  assets/questions_template.tex     question paper template
  assets/solutions_template.tex     solutions template with tagged marking, appendices and toolbox
  assets/checklist_template.html    the checklist page (data-driven, self-contained)
  assets/author_checklist.json      optional author checklist data
  scripts/check_booklets.py         consistency, structure, modelling share, hook reach, file names, deliverables, leaks
  scripts/make_checklist.py         checklist JSON -> HTML page
  scripts/render_sheets.py          PDF pages -> contact sheets
examples/MultiBandFractionalThoulessPumps_RPhO/   the deliverables of worked example 1 (3 files)
examples/mb1-fractional-pump/       its sources: LaTeX, checklist data, figure and answer scripts
examples/DisorderInducedNonlinearHallEffect_RPhO/ the deliverables of worked example 2 (3 files)
examples/disorder-hall-pump/        its sources: LaTeX, checklist data and builder, answer script
```

## License

MIT. The example booklets cite their source papers; no text from them or from any exam is reproduced.
