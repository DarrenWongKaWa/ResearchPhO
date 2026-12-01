# Textbooks and lecture notes as sources

ResearchPhO was built for research papers. A textbook chapter or a set of lecture notes works as well, with the
changes below. The workflow, the standards S1-S8, the macros and the three deliverables stay the same.

## What changes

| Paper source | Textbook or lecture-note source |
| --- | --- |
| the question each paper answers, and its answer | the question each section answers, and its answer (one sentence each) |
| paper map (Appendix A) | chapter map: the sections used, why they carry the logic of the chapter, the sections left out and why |
| chain of objects from the model to the measured quantity | chain from the section's starting object to the results that later chapters use |
| open links: what the papers leave open | open links: what later chapters close (O-calc) and what is still open in the literature (O-theory) |
| language map of the paper's jargon | language map of the book's notation and names, with the book's equation numbers |

## Choosing what to examine

1. List the sections and, for each, the results that later sections use. The load-bearing sections are the ones
   whose results are used most; one problem per load-bearing section is a good default. Name the sections left
   out and the reason (a prerequisite, an extension, already examined).
2. When several exams come from one book, keep a register of the sections, toy models and questions already used.
   No question repeats an earlier one; an earlier result may be given under "Useful information".
3. Prefer exactly solvable toy models: a single mode, a two-level system, an atom without hopping, a
   zero-dimensional integral, an infinite-range model. Every approximate answer can then be checked against the
   exact one, by the reader and by the answer script. These toy models are reductions in the sense of D5 in
   [exemplars](exemplars.md); the design principles D1-D7 apply to textbook sources as well.

## Notation and copyright

Follow the book's conventions and cite its sections and equation numbers in footnotes and in Appendix D. Write
every sentence, figure, problem and number anew: do not reproduce passages, exercises or figures of the book. A
single key formula may be quoted with its equation number.

## Reader gap

Graduate textbooks, for example in many-body theory or field theory, assume much more than the four core courses.
Apply the reader-gap rules of `SKILL.md` ("Decide first"): either agree a different reader with the user, or keep
the reader and give every problem a background paragraph with a figure in its introduction and at least one
`\hint`; then run `scripts/check_booklets.py --reader-gap`.

## Mapping a research text onto the book (optional companion)

A reader who studies a book for a research project profits from a short map: each step of the research text, the
book section behind it, one key formula of that section with its equation number, and whether the research text
already uses it or will need it next. Keep it to a few pages; it is not one of the three deliverables.
