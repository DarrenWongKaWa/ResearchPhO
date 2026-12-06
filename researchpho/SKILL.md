---
name: researchpho
description: ResearchPhO - learn research papers from outside your field by turning them into a physics-olympiad theory exam written to IPhO/APhO/PanPhO standards. The reader, an undergraduate who knows the four core physics courses, models and solves each paper's key steps. Unfamiliar mathematics or underspecified text does not block the reader. The exam translates the field's language into standard physics and shows what question each paper answers. Output, in one folder named Topic_RPhO, is a question paper and solutions with a marking scheme, each as PDF and LaTeX source, and one HTML checklist of the tools and ideas each question needs and of the open research problems. Use when someone wants to understand papers outside their field, enter a new field quickly, write olympiad-style problems from papers, turn a proposal into an exam with an available/missing register, or audit such an exam. Triggers include ResearchPhO, RPhO, learn this paper by solving problems, papers outside my field, 用论文出题, 奥赛风格, 快速入门新领域.
---

# ResearchPhO: learn papers from outside your field by solving them

Version 1.5.0.

Papers from another field are hard to read mostly because of their language, not their physics. A term such as
"flavor", "horizontal generator" or "prethermal" often names something the reader already knows under another name.
Physics-olympiad problems are written for exactly this situation. An IPhO/APhO/PanPhO problem expects the student
to model and solve a new situation independently, but it must not let mathematics or an underspecified sentence block
the student. ResearchPhO converts the papers themselves into such an exam. Solving it shows what question each paper
answers, how the answer is obtained, and what is still open.

The reader is an undergraduate who knows the four core physics courses (classical mechanics, electromagnetism,
quantum mechanics, thermal and statistical physics) and their mathematics, unless the user names another reader.

## Deliverables: five files in one folder

Choose a `<topic>`: the short title of the main source in CamelCase, letters and digits only (for example
`MultiBandFractionalThoulessPumps` or `QFTExercisesH1H2`). Create the folder `<topic>_RPhO/`. Every file name starts
with the same `<topic>`, so that files from several exams do not collide once they leave their folders. The folder
holds exactly five files:

| File | Content |
| --- | --- |
| `<topic>-question.pdf` | Exactly an IPhO/APhO theory paper: general instructions; three independent problems of 10 points (30 points, 5 hours); each problem has an introduction that ends with the question the paper answers, figures, given data, "Useful information", and parts A, B, ... with boxed subquestions and their points. Nothing else. |
| `<topic>-sol.pdf` | Answers and marking scheme per problem, each marking number tagged (C) computation or (M) modelling, answer figures; then Appendices: A paper map (question each paper answers, language map, chain of objects, open-link table), B source/scope/open notes per question, C register of available and missing results, D teacher notes, E toolbox (the smallest worked example of every tool the question paper states). |
| `<topic>-checklist.html` | One self-contained page. The main line runs through the exam question by question; beside each question, the computation tools (blue, left) and modelling ideas (orange, right) it needs beyond the reader's level, each with a title, one short note and a linked reference. The line ends with the research segment: the chain of objects of Appendix A, with its open links, O-calc (amber, left) and O-theory (red, right). Every item has a checkbox; progress per category and per problem. |
| `<topic>-question.tex`, `<topic>-sol.tex` | The LaTeX sources of the two booklets. Each is one self-contained file (no `\input`, no image or data files) that compiles to its PDF with pdflatex, run twice. |

Give the two sources these names from the start, so that pdflatex writes the PDFs under their final names. Keep
scripts, `<topic>-checklist.json`, logs and every other intermediate file in a separate working folder, never in
`<topic>_RPhO/`. A quick version has one problem of 10 points and the same five files.

## Olympiad standards built into ResearchPhO

Each standard comes from the IPhO/APhO statutes and syllabus, the official exam booklets and marking schemes, or the
PanPhO comprehensive test. Each one is a rule here, with the step that enforces it.

| # | Olympiad standard (source) | ResearchPhO rule | Enforced by |
| --- | --- | --- | --- |
| S1 | Theory exam: three problems, 30 marks in total, 5 hours (IPhO and APhO statutes) | three independent problems of 10 points, 3-5 parts each; a quick version has one 10-point problem | template; `check_booklets.py --problem-total 10` |
| S2 | Problems test creativity and understanding of physics, not mathematical virtuosity or speed (IPhO syllabus) | every problem contains modelling questions; more than half of each problem's marks are (M) | question plan (step 5); (M)/(C) tags; `check_booklets.py` modelling share |
| S3 | Solvable with standard mathematics, without extensive numerical calculation (statutes); small share of marks for mathematical manipulation; approximate solutions earn partial credit (IPhO syllabus) | only mathematics the reader has; any other tool stated in one line under "Useful information" and worked in Appendix E | cold read; trial solve; marking tags |
| S4 | Concepts outside the syllabus may appear only if the text explains them "in terms of topics in the Syllabus"; problem texts are concise (IPhO syllabus) | the paper's language is translated: standard physics words first, the paper's term in parentheses at first use; every term and symbol defined in the text where it first appears | language map; cold read |
| S5 | Context and given data before each question; boxed subquestions with points; itemized marking scheme (IPhO/APhO booklets) | `\problem`, `\parttitle`, `\question`; `\marking` lines that add up to the points; answers are written on plain sheets, labelled by question (no answer-sheet booklet) | templates; `check_booklets.py` |
| S6 | Research topics in olympiad problems (PanPhO comprehensive test syllabus: "科研最新进展"; IPhO 2016 problem on the LHC) | the papers are the problem source, at IPhO-like difficulty for the reader | steps 1-4 |
| S7 | Problems are independent; one English master text translated by team leaders (APhO statutes) | each problem restates its model; symbols and labels stay identical in translations | cold read per problem |
| S8 | Problems are moderated by an international board before the exam (IPhO/APhO) | no board exists here: scripts, a cold read and a trial solve by fresh agents, independent recomputation and sign checks, and a review by an expert of the field when the exam matters | steps 6 and 10 |

Details and sources: [olympiad formats](references/olympiad_formats.md).

## Two things every problem must make visible

1. **The question the paper answers.** The introduction ends with that question in plain words ("Can repulsion
   make this pump carry half a particle per period at integer filling, and why?"). The last part of the problem
   reaches the paper's answer, or the closest form that can be derived in an exam.
2. **The paper's language in standard physics.** Use the standard word and put the paper's term in parentheses at
   first use: "localized orbitals built from the Bloch states (Wannier orbitals)". The reader then recognizes the
   term when reading the paper. The full language map goes to Appendix A.

## Design principles from excellent olympiad problems

The best IPhO and APhO problems teach well for reasons that can be copied. Plan them for every problem (step 5);
the exemplars, with links and analysis, are in [exemplars](references/exemplars.md).

- **D1 Story hook**: the introduction opens with a real object, device or phenomenon and an open question about it.
  The hook reaches every part: a part either uses it (one of its questions asks about the hook's object or reads
  its data) or opens with a bridge sentence that states how the part's object is related to the hook's, as an
  equation where one exists. A hook that fewer than two questions use is decoration.
- **D2 Real data**: for a paper source, a late part reads the paper's data (a figure or a table) with the model
  built in the earlier parts.
- **D3 Landing number**: every problem lands on a number that the solutions compare with the source or the frontier
  value.
- **D4 Targeted misconception**: every problem defeats at least one common misconception.
- **D5 Reduction**: physics beyond the reader is replaced by a solvable proxy (lower the theory, lower the
  dimension, a mechanical analogue, a linearized model, scaling, a given result, one step of a large facility),
  and the solutions name the replacement.
- **D6 Let the reader model**: at most half of each problem's questions say "show that"; every problem has an
  estimation, scaling or open-modelling question.
- **D7 Design commentary**: the solutions end each problem with a short commentary on D1-D5. It states the hook
  reach: the questions that use the hook and the parts that are bridged to it.

## Decide first (ask only what you cannot infer)

| Choice | Default |
| --- | --- |
| Reader | an undergraduate who knows the four core physics courses and their mathematics (linear algebra, calculus, Fourier series, complex numbers); see the reader gap below |
| Size | full exam: 3 problems x 10 points, 5 hours; quick version: 1 problem, 10 points |
| Purpose | learning material: the exam format keeps the quality; the time limit and any ranking are optional, and every step stays reachable |
| Language | the user's language for the booklets; keep symbols and labels identical across translations |
| Sources | list them; anything unpublished stays out of public outputs; a textbook or lecture notes: see [textbook sources](references/textbook_sources.md) |

**Reader gap.** List what the sources assume. If it goes beyond the reader, for example a graduate textbook in
many-body or field theory for an undergraduate reader, say so before writing, and either agree a different reader
with the user or keep the reader and apply these rules: every problem introduction has a background paragraph that
states the missing ideas in terms of the four core courses, with a figure; every problem has at least one `\hint`
at a step that needs a tool beyond the reader; every such tool is in "Useful information" and in Appendix E. Check
with `scripts/check_booklets.py --reader-gap`.

## Workflow (each stage has an exit check)

1. **State what each paper answers.** One sentence for the question, one for the answer. Exit: both sentences per paper.
2. **Make the language map**: for each term of the paper, (i) the physical process or picture it names, (ii) the
   familiar equivalent the reader already knows, (iii) how it is computed or measured. A term with no familiar
   equivalent is a new concept: mark it and make sure a question teaches it. Exit: every term that a cold reader
   flags is in the map. See [question design](references/question_design.md).
3. **Map the field as a chain of objects** from the model to the measured quantity; label each arrow stated in a
   source, project result, derivable here, or open. Split the open arrows into **O-calc** (existing theory is
   enough; a calculation is missing) and **O-theory** (the closest existing theory needs a hypothesis that fails
   here, or no method exists); for O-theory, record that theory and the failing hypothesis. Exit: every open arrow
   has a kind, and the shared gap of the O-theory arrows is stated in one sentence.
4. **Split the chain into three independent problems** of 10 points and 3-5 parts each.
5. **Write the questions.** One verb each (Find, Prove, Show, Evaluate, Explain), a checkable answer, 0.2-2.5 points.
   Archetypes: modelling, bookkeeping, exact identity, solvable toy model, counterexample, bound chain, data
   interpretation, decision rule, synthesis. Every problem has modelling questions (S2); a pure derivation gets a last
   part that asks what the result establishes and what it does not. Check the mathematics budget (S3). Before
   writing, plan per problem the hook and its reach part by part, the data, the landing number, the misconception,
   the reduction and the estimation or open-modelling question (D1-D6), next to the closest exemplar.
6. **Write each introduction and its "Useful information"**, ending with the question the paper answers. Start
   every part that leaves the hook's object with its bridge sentence (D1). Exit: a **cold read**: a fresh agent
   reads one problem and lists (a) every term, symbol or number it cannot interpret, (b) every step blocked by
   mathematics that is not provided, (c) the question the paper answers, in its own words, (d) for each part, what
   the part has to do with the object of the introduction. Repeat until (a) and (b) are empty, (c) matches step 1
   and (d) has an answer from the text for every part.
7. **Draw figures that show the set-up, never the answer**, numbered "Figure 1.3" with a plain caption; compute
   physical figures from the model and state their scope. Define every symbol of a figure in the text as well.
   Coverage: the introduction of every problem has at least one set-up or apparatus figure; every part that brings
   in a new geometry, apparatus, level or band scheme, measurement or data set has its own figure; aim for one
   figure per one or two questions (the worked example has 13 figures for 18 questions). Kinds: apparatus,
   notation and geometry, level and band diagrams, data, process diagrams (the diagrams of a calculation), and
   templates (empty axes, labelled points) for every question that asks for a sketch, a drawing or a plot. Refer
   to every figure from the text with `Fig.~\ref{...}`. Exit: the figure lines of the checker show no warning.
   See [booklet layout](references/booklet_layout.md).
8. **Write solutions and marking**; box final answers; marking lines add up to the points; tag each number (C) or
   (M), with more than half of each problem in (M). End each problem with its design commentary (D7), which states
   the hook reach. Move every scope note, open condition, source remark and research-plan item into Appendices A-D.
   Write Appendix E, the toolbox.
9. **Write the checklist** `<topic>-checklist.json`: per question, the tools and modelling ideas beyond the reader's
   level (title, one short note, one reference with a link); then the research segment (the chain of objects and
   its open links). Build it with `scripts/make_checklist.py <topic>-checklist.json <topic>-checklist.html`. See
   [booklet layout](references/booklet_layout.md).
10. **Verify**: `scripts/check_booklets.py <topic>-question.tex <topic>-sol.tex --total 30 --problem-total 10
    --checklist <topic>-checklist.json`, with `--reader-gap` when the reader-gap rules apply; a script for every
    derivable answer; independent sign checks; a **trial solve** by a fresh agent at the reader's level; two
    compiles with zero overfull boxes; `scripts/render_sheets.py` and a look at every page.
    See [verification](references/verification.md).
11. **Deliver**: copy the two PDFs, the two sources and `<topic>-checklist.html` into `<topic>_RPhO/`, nothing else.
    Run the checker once more with `--deliverables <topic>_RPhO`: it compares the five files with the checked
    ones. Public versions contain no unpublished data, internal paths or "supplied in this conversation".

## Top pitfalls (details in [case study](references/case_study_mb1.md))

1. Research-status frames or notes in the question paper ("available", "not established", "source/scope"). They are
   not olympiad style and distract the solver; they belong in the solution appendices.
2. The paper's jargon copied into the problem without translation; the reader is then blocked by language (S4).
3. A step that needs mathematics the reader does not have, without a one-line statement in "Useful information" (S3).
4. Problems that only check algebra and never ask the reader to model (S2).
5. An introduction that never says what question the paper answers.
6. A note, title or caption that states an answer ("ILLUSTRATIVE 200T").
7. One symbol, several meanings; a symbol defined only in a figure caption; problems that depend on each other.
8. After regrouping questions: drifting marks and cross-references; relabel with a map and check by script.
9. `pdflatex ... > name.out` overwrites hyperref's bookmark file.
10. A paper's printed formula can disagree in sign with its own figure; check every sign independently.
11. Too few figures: a part that brings in a new set-up, level scheme or measurement without a figure, or a question
    that asks for a sketch without a template. The checker counts figures per problem and per part.
12. A source far above the reader, such as a graduate textbook, written up like a paper from a neighbouring field:
    no background paragraphs, no hints. Apply the reader-gap rules.
13. A guided derivation: question after question says "show that", and the reader follows the source instead of
    modelling (D6). The checker reports the share per problem.
14. A problem that ends in a formula with nothing to compare: no landing number, no data, no comparison with the
    source (D2, D3).
15. A hook that stops after the first parts: the introduction tells the story of one object, the later parts treat
    another, and no sentence says how the two are related. The reader then asks what the story has to do with the
    problem. State the reach of the hook part by part (D1); the checker reads it from the design commentary.
16. Deliverables with the same names in every exam (`questions.pdf`): files from several exams collide once they
    leave their folders, and a PDF without its source cannot be corrected. Every name starts with the topic, and
    the two sources are delivered.

## Helping a reader who solves the exam

When a reader asks for help while solving, answer step by step: the purpose of the part, how to read its figure,
one hint before each step, and no boxed answer before the reader asks. The checklist is the reader's map. Rules and a
worked example: [tutor mode](references/tutor_mode.md).

## Proposal mode

The last part of problem 3 becomes the synthesis question ("list the inputs that must still be derived; why do
window-by-window certificates not locate the first failure?"); the available/missing register goes to Appendix C.
See [proposal mode](references/proposal_mode.md).

## Files

```
SKILL.md                         this file: deliverables, standards S1-S8, workflow, pitfalls
references/olympiad_formats.md   IPhO, APhO, PanPhO comprehensive test: rules, sources, what ResearchPhO copies
references/question_design.md    what the paper answers, language map, chain, problems, archetypes, maths budget
references/booklet_layout.md     deliverable folder, booklets, appendices, toolbox, macros, checklist schema
references/verification.md       checker, marking tags, cold read, trial solve, answer scripts, rendering, leaks
references/proposal_mode.md      proposal -> chain -> register -> synthesis question
references/tutor_mode.md         helping a reader while they solve: hints, notation rules, misreadings
references/textbook_sources.md   textbooks and lecture notes as sources: chapter map, overlap register, copyright
references/exemplars.md          design principles D1-D7, hook reach, reduction techniques, exemplar IPhO/APhO problems
references/case_study_mb1.md     how the worked example was built, revision by revision
assets/questions_template.tex    strict IPhO/APhO question paper (3 problems x 10 points)
assets/solutions_template.tex    solutions, (C)/(M)-tagged marking scheme, Appendices A-D, toolbox Appendix E
assets/checklist_template.html   the checklist page (data-driven, self-contained, light and dark, phone width)
assets/author_checklist.json     optional author checklist: workflow steps, standards S1-S8, checks
scripts/check_booklets.py        labels, points, marking sums, modelling share, figures, hints, design, hook reach,
                                 file names, deliverable folder, leaks, checklist
scripts/make_checklist.py        checklist JSON -> validated, self-contained HTML page
scripts/render_sheets.py         PDF pages -> contact sheets for visual inspection
```
