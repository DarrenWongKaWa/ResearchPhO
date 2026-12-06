# Changelog

## 1.5.0 (2026-12-06)

Two rules that a reader showed to be missing. The exam was built from the exercise sheets of a field-theory
course. The introduction of its first problem told the story of a glass sphere cooled to the ground state of its
trap. The first two parts were about that oscillator; the last two drew Feynman diagrams of a field, and one
clause of the introduction was all that linked them. The reader asked what the story had to do with the problem.
The same reader had several exams whose files were all named `questions.pdf`, `solutions.pdf` and
`checklist.html`, and no sources. The standards S1-S8 and the macros are unchanged; existing booklets compile and
pass without errors, with new warnings where the hook reach is not stated and where files keep the old names.

- **Hook reach (D1).** The story hook now has to reach every part. A part either uses the hook (one of its
  questions asks about the hook's object or reads its data) or opens with a bridge sentence that states how its
  object is related to the hook's, as an equation where one exists. At least two questions use the hook, and at
  least as many parts use it as are only bridged; otherwise the hook is decoration. `SKILL.md`: D1, D7, steps 5, 6
  and 8, pitfall 15. `references/exemplars.md`: new section "Hook reach" with the definitions, four rules and the
  case of the sphere, whose bridge is "a free field is one such oscillator for each wave vector, and its
  propagator is the sum of theirs". `references/question_design.md` and `references/booklet_layout.md`: where the
  bridge sentence stands in the question paper.
- **Design commentary (D7).** It states the reach in one sentence that the checker reads, for example
  `\emph{Hook reach}: used in A.4 and B.4; bridged in Parts C and D (...)`.
- **Cold read.** A fourth item: for each part, what the part has to do with the object of the introduction, with
  the sentence that says so (`SKILL.md` step 6, `references/verification.md`, `references/question_design.md`).
- **Tutor mode.** Rule 10, the story question: answer it from the hook reach; a missing bridge sentence is a defect
  of the paper.
- **Deliverables: five files, named after the topic.** The folder `<topic>_RPhO/` holds `<topic>-question.pdf`,
  `<topic>-sol.pdf`, `<topic>-checklist.html` and the two LaTeX sources `<topic>-question.tex` and
  `<topic>-sol.tex`. `<topic>` is the short title of the main source in CamelCase, letters and digits only. Every
  name starts with it, so that files from several exams do not collide once they leave their folders. Each source
  is one self-contained file that compiles to its PDF with pdflatex, run twice; the checklist data is named
  `<topic>-checklist.json` and stays in the working folder. `SKILL.md`: the deliverables section, steps 9-11,
  pitfall 16; `references/booklet_layout.md`; `references/verification.md`.
- **Checker.** `scripts/check_booklets.py`:
  - the design report shows the hook reach per problem (the questions that use the hook, their parts, the bridged
    parts) and warns when the commentary states no reach, when the reach cites a label that is not a question of
    the problem, when a part is neither used nor bridged, when fewer than two questions use the hook, and when
    more parts are bridged than use it;
  - warnings when the sources are not named `<topic>-question.tex` and `<topic>-sol.tex` with one `<topic>`, when
    the checklist is not named `<topic>-checklist.json` or `.html`, and when a source reads another file
    (`\input`, `\include`, `\includegraphics`, a bibliography file, a data file read by pgfplots);
  - the new option `--deliverables <topic>_RPhO` checks the delivered folder: its name, the five files and
    nothing else, the two sources identical to the checked ones, the two PDFs identical to those next to the
    checked sources, and a checklist page with every scored question and the same points (errors); a PDF older
    than its source (warning).
- **Templates.** The solutions template ends Problem 1 with a design commentary that states the hook reach; the
  question template shows where a bridge sentence stands; both say under which name to save them.
- **Author checklist.** New check `c-hook-reach` (step 6); `c-deliver`, `c-design-plan` and
  `c-design-commentary` reworded; step 11 delivers five files.
- **Frontmatter.** The description names the new output. The trigger phrase "olympiad-style problems from papers"
  stood in it twice and now stands once (1014 of 1024 characters).
- **README.** The five files; the contents list now names `references/textbook_sources.md` and
  `references/exemplars.md`.
- **Tested on the exam that showed the gap.** Under the new checker its three design commentaries state no hook
  reach (three warnings), and its files have the old names (one warning). After the revision (a bridge sentence
  at the start of three parts, one of them with the equation above, the reach in the three commentaries, and the
  new names) the checker reports the reach of every problem, finds the delivered folder identical to the checked
  files, and both sources compile on their own in an empty folder.
- **Examples.** Unchanged. They were built with earlier versions and keep the file names of those versions; the
  checker adds one warning about the names to each (18 and 15 warnings, no errors).

## 1.4.0 (2026-11-30)

ResearchPhO exams are learning material, not a competition: the olympiad format keeps the quality, and what decides a
problem is what it teaches and how. This release turns the design of the best IPhO and APhO problems into rules,
references and checks. The deliverables, the standards S1-S8, the macros and the templates are unchanged; existing
booklets compile and pass without errors, with new warnings where the design principles are missing.

- **Design principles D1-D7** (`SKILL.md`, new section): a story hook (D1), real data read with the model (D2), a
  landing number compared with the source (D3), a targeted misconception (D4), a named reduction of physics beyond
  the reader (D5), room for the reader to model, with at most half of the questions saying "show that" and at least
  one estimation or open-modelling question (D6), and a design commentary at the end of each problem's solutions
  (D7). Step 5 plans D1-D6 per problem next to the closest exemplar; step 8 writes D7. Two new pitfalls (13, 14).
- **Purpose** (`SKILL.md`, "Decide first"): learning material by default; the time limit and any ranking are
  optional, and every step stays reachable.
- **Exemplar library** (new `references/exemplars.md`): the principles with their sources, seven reduction
  techniques, and 18 analysed problems from IPhO 2012, 2016, 2018, 2019, 2022, 2023 and 2025 and from APhO 2019
  and the 22nd APhO, with links to the official booklets or public mirrors, and how to use them in steps 4, 5 and
  8. The library stores links and analysis only, no problem texts.
- **Checker**: `scripts/check_booklets.py` reports per problem the share of "show that" questions, the estimation
  and open-modelling questions, and whether the solutions contain a design commentary; it warns above one half, at
  zero, and when the commentary is missing.
- **Layout, verification, textbook sources**: the design commentary in the solutions layout; the new checker report
  in `references/verification.md`; toy models of textbook sources named as reductions.
- **Author checklist**: new checks `c-design-plan`, `c-open-modelling` (step 5) and `c-design-commentary` (step 8).
- **Examples and earlier exams**: the two examples predate the principles. The checker finds no estimation question
  in any problem of `examples/mb1-fractional-pump` and 7 "show that" questions out of 12 in problem 2 of
  `examples/disorder-hall-pump`; neither has a design commentary. Three exams built with 1.3.0 from a graduate
  textbook have 30 to 100% "show that" questions per problem and almost no estimation questions, which is the
  guided-derivation failure that D6 names.

## 1.3.0 (2026-11-30)

Exams now carry olympiad-style figures throughout, and sources far above the reader get explicit scaffolding. The
deliverables, the standards S1-S8, the macros and the templates are unchanged; existing booklets still compile and
pass without errors, with new warnings where figures, references or hints are missing.

- **Why.** Step 7 said what a figure may show (the set-up, never the answer) but not how many figures an exam needs
  or where. An exam with 3 figures for 29 questions passed every check, and undergraduate readers found it hard to
  start: IPhO papers draw the apparatus, the geometry, the levels and the data of almost every part. The worked
  example had learned this in its revision 4 ("16 set-up pictures"), but only the case study recorded it.
- **Figure coverage.** Step 7 of `SKILL.md` and the Figures section of `references/booklet_layout.md` now require a
  set-up or apparatus figure in every problem introduction, a figure in (or referred to by) every part that brings
  in a new geometry, apparatus, level or band scheme, measurement or data set, and at most two questions per figure
  (the worked example: 13 figures for 18 questions). They list the kinds of figure, ask for a `\ref` to every
  figure, and ask for a template (empty axes, labelled points) for every question that asks for a sketch, a drawing
  or a plot. Templates stay in the question paper; there is still no answer-sheet booklet.
- **Checker.** `scripts/check_booklets.py` prints the figures and questions per problem and warns when a problem
  introduction has no figure, a part has no figure and refers to none, a problem has more than two questions per
  figure, a figure is never referred to outside its own panel, or a sketch, drawing or plot question refers to no
  figure. The new option `--reader-gap` also warns when a problem has no `\hint` or an introduction shorter than 100
  words.
- **Reader gap.** `SKILL.md` ("Decide first") asks the author to list what the sources assume. When it goes beyond
  the reader, for example a graduate textbook for an undergraduate, the author either agrees a different reader
  with the user or gives every problem a background paragraph with a figure and at least one hint, and runs the
  checker with `--reader-gap`. Two new pitfalls (11, 12) name both failures.
- **Textbooks as sources.** New reference `references/textbook_sources.md`: a chapter map instead of a paper map,
  how to choose the load-bearing sections, a register against overlap between exams from one book, exactly solvable
  toy models, notation and copyright, and an optional map from a research text onto the book.
- **Author checklist.** Three new checks in `assets/author_checklist.json`: figure coverage, figure references and
  templates (step 7), reader gap (step 6).
- **Examples.** The two examples are unchanged and predate these rules. `examples/mb1-fractional-pump` meets the
  density rule (13 figures, 18 questions); the checker reports 8 figure warnings: 5 figures referred to by number in
  the text instead of `\ref`, two parts without a figure and one introduction without one.
  `examples/disorder-hall-pump` (9 figures, 33 questions) gets 10 figure warnings, including the density warning in
  all three problems and two sketch questions without a template.

## 1.2.2 (2026-11-11)

The frontmatter of `SKILL.md` is valid again, and a check keeps it valid. Nothing else in the skill changes: the
body of `SKILL.md` (apart from its version line), the references, templates, scripts and examples are as in 1.2.1.

- **What was wrong.** The `description` in the frontmatter of `researchpho/SKILL.md` was not valid YAML. The value
  was not quoted and contained a colon followed by a space: `Output: three ...` at first, and
  `<PaperName>_RPhO: the question paper ...` from 1.2.0. A strict YAML parser stops there. The skill-creator
  validator (`quick_validate.py`) reported `mapping values are not allowed here`. Claude Code's documentation says
  that a skill whose frontmatter does not parse still loads, but with no field set. The uses and the trigger
  phrases in the description then do not reach the model that selects skills.
- **Since when.** Every commit from `9bb0780` (2026-10-17) on, thus releases 1.0.0, 1.1.0, 1.2.0 and 1.2.1. The two
  commits before it were valid. The description also broke two more rules of the validator. It was longer than
  1,024 characters from 1.1.0 (1,358 characters, then 1,260 from 1.2.0). It contained angle brackets from 1.2.0
  (`<PaperName>`).
- **New description.** 1,022 characters, valid as an unquoted YAML value, no angle brackets. It keeps the purpose,
  the uses and every trigger phrase. It no longer lists the details of the three deliverables (the number of
  problems and their points, the marking tags, the appendices, the linked references). The "Deliverables" section
  of `SKILL.md` has them. The description writes the folder name as `PaperName_RPhO`. The body keeps
  `<PaperName>_RPhO/`.
- **Check on every push and pull request.** `.github/workflows/check-frontmatter.yml` runs
  `.github/scripts/check_frontmatter.py` on `researchpho/`. The script does a strict YAML parse of the frontmatter
  (one mapping, no key twice). It then checks the name format, the absence of angle brackets in the description
  and its length (at most 1,024 characters). The script is part of this repository and needs only PyYAML. Before a
  commit that changes the frontmatter, run `python3 .github/scripts/check_frontmatter.py researchpho`.

## 1.2.1 (2026-10-20)

A second worked example; the skill itself is unchanged.

- **Worked example 2.** *How does disorder enter a model, a Hall current and a pump?* Deliverables in
  `examples/DisorderInducedNonlinearHallEffect_RPhO/` (questions 18 pages, solutions 24 pages, checklist with 33
  questions, 15 tools, 31 ideas, 4 O-calc and 5 O-theory links); sources in `examples/disorder-hall-pump/`. Built
  from several papers at once (anomalous-Hall review, disorder-induced nonlinear Hall effect and its quantum
  revision, average-symmetry topology, fractional pump with the Niu-Thouless invariant) around one research
  question: how a microscopic disorder model is built and then used for responses and for pumping in large systems.
  Modelling share 57%, 64%, 64%.
- The example's README records what the cold read and the trial solve changed: an inconsistency between a
  neglected overlap and the quantity asked for, symbol clashes, missing tools in one problem's "Useful information",
  and four answer or wording corrections.

## 1.2.0 (2026-10-19)

Three deliverables, one checklist, no answer sheets.

- **Deliverable folder.** The agent delivers exactly three files in `<PaperName>_RPhO/`: `questions.pdf`,
  `solutions.pdf` and `checklist.html`. LaTeX sources, scripts, data and build files stay in a separate working folder.
- **One checklist.** The study guide and the research checklist are merged into one page (schema
  `researchpho-checklist/2`). The exam runs down the middle question by question, with points; computation tools
  (blue) and modelling ideas (orange) sit beside each question, each with a title, a short note and a linked reference;
  the line ends with a research segment of open links, O-calc (amber) and O-theory (red). New layout: serif display
  type, sans body, mono labels, grid background; progress per category, per group and in total; filters; two-click
  reset; light and dark; one column at phone width. `make_checklist.py` validates the four categories and their
  sides, and allows only tools and ideas on exam nodes and only O-calc and O-theory links on research nodes
  (profile `rpho`, the default; `author` and `generic` remain).
- **No answer sheets.** The reader writes on plain sheets and labels each answer with its question.
  `scripts/make_answer_sheets.py` is removed; the question template says so in its instructions.
- **Reader.** The default reader is an undergraduate who knows the four core physics courses.
- **Tutor mode** is kept as a short reference for a reader who asks for hints; the checklist covers what each question
  needs.
- `check_booklets.py`: `--checklist checklist.json` (alias `--guide`) checks the exam segment against the booklets;
  research nodes are not counted as questions.
- **Worked example.** Deliverables in `examples/MultiBandFractionalThoulessPumps_RPhO/` (questions 14 pages, solutions
  28 pages, checklist with 18 questions, 11 tools, 18 ideas, 2 O-calc and 4 O-theory links); sources in
  `examples/mb1-fractional-pump/` with one `checklist.json`. The answer sheets, study guide and research checklist
  files are removed.

## 1.1.0 (2026-10-19)

Support for the reader who solves the exam: tutor mode, a study guide, a toolbox appendix, a trial solve, and marking
tags that measure the modelling share.

- **Tutor mode** (`references/tutor_mode.md`, a section in `SKILL.md`). For each question the agent prepares a card:
  the purpose of the part, a figure-reading table, the language-map entries used, the steps with one hint each,
  sanity checks (a limit, units, a small case), likely misreadings with corrections, and the research step. Rules:
  lead with questions, let the reader compute each step first, show no boxed answer before the reader asks; name
  every symbol before use and give each object one letter; introduce a picture (such as the Bloch vector) before
  using it; write every change of frame or representation as a table "quantity, description 1, description 2,
  relation"; give a tiny worked example before a new mathematical tool. Includes a seed list of misreadings and a
  worked card for 1.C.1 of the example.
- **Checklist flowcharts**, a new data-driven component (`assets/checklist_template.html`, schema
  `researchpho-checklist/1`). A main line of grouped nodes, two categories of items on its sides in their own colours
  and frames, a checkbox and a one-line note per item, progress per category, overall and per group; ticks in
  `localStorage` behind try/catch; filters per category; two-click reset; light and dark themes; one column at phone
  width. New script `scripts/make_checklist.py` validates the JSON (profiles `study-guide`, `research`, `author`)
  and writes the page. Three uses:
  - **Study guide**, a fourth output: for a stated reader level (default: an undergraduate who knows the four core
    physics courses), what each question needs beyond that level, as computation tools (blue) and modelling ideas
    (orange), one resource each.
  - **Research checklist**: the chain of objects of Appendix A as the main line, its open links as O-calc (amber) and
    O-theory (red), ticked off as results close them.
  - **Author checklist** (`assets/author_checklist.json`): the eleven workflow steps, standards S1-S8 and the
    verification checks.
- **Marking tags.** Each number of a `\marking` line may carry (C) computation or (M) modelling. `check_booklets.py`
  reports the modelling share of the tagged marks per problem and warns below one half (standards S2, S3); untagged
  lines stay valid, and a tag that does not follow a number is flagged. New option `--guide` checks that the study
  guide lists every scored question once with the same points.
- **Toolbox appendix** (Appendix E of the solutions template): the smallest worked example of every tool from
  "Useful information", a hint or a given identity that is above the reader's level. Layout rules in
  `references/booklet_layout.md`.
- **Trial solve** (`references/verification.md`, section 1c): after the cold read, a fresh agent at the target level
  solves each question and records where it gets stuck and what it misreads; the records feed the tutor-card
  misreading lists, the toolbox, the study guide and candidate partial-credit lines.
- **Worked example.** New study guide (`study_guide.json`, `study_guide.html`: 18 questions, 11 computation tools,
  18 modelling ideas) and research checklist (`research_checklist.json`, `research_checklist.html`: 7 objects,
  2 O-calc and 4 O-theory links, from the open-link table of Appendix A). All 18 marking lines are tagged; pieces that mixed both kinds were split, keeping every
  question's points. The first tagging gave modelling shares of 45%, 34% and 40%, below one half. The marking lines were rebalanced within each question, every total unchanged, to 56%, 53% and 52%. New
  Appendix D toolbox (solutions now 28 pages), recomputed in `check_answers.py`. In 1.C.1 the field direction
  n(t) is now defined in the text, not only in the caption of Figure 1.5, the Bloch vector is introduced before the
  figure, and "Useful information" uses d for a generic unit vector.
- **Two kinds of open link.** The open label O is split into **O-calc** (existing theory is enough; a calculation
  is missing) and **O-theory** (the closest existing theory needs a hypothesis that fails here). A new section 1a
  of the question-design reference gives the classification test, and asks for each O-theory link the limit in which
  the failing hypothesis would hold. When several O-theory links fail on the same point, that shared gap is stated in
  one sentence.
- Appendix A of the solutions template has an open-link table (link, kind, closest existing theory, hypothesis that
  fails or closing calculation, shared gap). Appendices B and C record the kind of each open item. The same applies to
  the proposal-review summary.
- Worked example: the chain figure marks each step as D, O-calc or O-theory, and Appendix A has the open-link table;
  the solutions grew by one page.
- `check_booklets.py` reports "O-calc" and "O-theory" in the question paper as research notes.
- Worked example, Appendix B fixes: four notes that sat under the following question now stand under their own
  question (1.B.1, 1.D.1, 2.C.2, 3.C.1); 2.B.1 has its own scope notes; the "three separate statements" list is
  restored; stale references (a removed background section, "Part B describes its motion") and mentions of a proof
  that the public excerpt does not contain are removed; an unused frame-legend macro is deleted.

## 1.0.0 (2026-10-17)

First stable release of ResearchPhO: learn papers from outside your field by solving them as a physics-olympiad
theory exam.

- **Strict IPhO/APhO theory format.** Question paper with general instructions and three independent problems of
  10 points (30 points, 5 hours); each problem has an introduction, figures, given data, "Useful information", and
  parts A, B, ... with boxed subquestions. No status frames, source boxes or research notes in the question paper.
- **Olympiad standards S1-S8** from the IPhO/APhO statutes and syllabus, the official booklets and marking schemes,
  and the PanPhO comprehensive test, each written as a rule with the step that enforces it.
- **What each paper answers.** Every introduction ends with the question its paper asks; the last part reaches the
  paper's answer. Appendix A states each paper's question and answer.
- **Language map** with four columns: paper term, physical process or picture, familiar equivalent, how it is
  computed or measured. Terms with no familiar equivalent are marked "new" with the questions that teach them.
- **Mathematics budget and modelling questions**: only mathematics the reader has, anything else stated in
  "Useful information"; at least one modelling question per problem.
- **Cold read** by a fresh agent: undefined terms, steps blocked by mathematics, and the paper's question in its
  own words.
- **Solutions** with itemized marking scheme and Appendices A-D (paper map, source/scope/open notes per question,
  available and missing results, teacher notes).
- **Templates** for questions and solutions; **scripts** `check_booklets.py` (labels, points per problem, marking
  sums, answer sheets, leaks, problem structure, research notes in the question paper), `make_answer_sheets.py`,
  `render_sheets.py`.
- **Worked example** `examples/mb1-fractional-pump`: three problems, 18 questions, 30 points, built from
  arXiv:2504.09338 and arXiv:2608.06777.

## Pre-release history

- 0.2.0 (2026-10-17): renamed ResearchPhO; strict olympiad format; answer sheets; research context moved to
  solution appendices; PanPhO reference limited to the comprehensive test.
- 0.1.0 (2026-10-17): first version as `paper-to-olympiad`, with Background, Toolkit and Glossary pages and
  colour-coded frames in the question booklet.
