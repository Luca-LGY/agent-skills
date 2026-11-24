---
name: solidworks-pdf-guide
description: Use when a SolidWorks exercise, engineering drawing, screenshot, assignment PDF, or text specification needs a beginner-friendly illustrated modeling guide, especially a Chinese PDF that shows each button, selection, sketch click, and dimension. Includes SolidWorks 建模题、题图、逐步操作、点哪里、中文配图 PDF.
---

# SolidWorks illustrated PDF guide

Turn the requested problem into a hands-on tutorial. Pair every step that calls for a click, selection, or sketch gesture with a numbered visual cue. Write so a beginner can reproduce the model with the tutorial open beside SolidWorks.

## Read the task and choose the modeling route

1. Use the user's attachments or text as the source of geometry. For a PDF, read the text and render the relevant drawing pages. Compare orthographic and auxiliary views, dimensions, origin, symmetry, units, depths, and any required features. Treat written dimensions as authoritative where a view differs in apparent scale.
2. Use the requested software version and interface language. When absent, default to SolidWorks 2026 with English button labels and Chinese explanations. State that layout assumption in the guide. Consult the versioned official SOLIDWORKS Design Help for uncertain commands, menu names, or end conditions.
3. Build the feature order that fits the task. Choose a plane and a first feature, then decide where each later sketch sits and whether to add, remove, mirror, or pattern material. For an assembly or drawing exercise, apply the same selection and verification pattern to components, mates, or views. Respect the requested design intent and any explicit assignment conditions.
4. Resolve derived geometry with relations, dimensions, or a short calculation. Name any consequential missing or ambiguous dimension at the step it affects. Carry it symbolically or show a clearly labeled working assumption when useful. Complete the sections that the drawing supports. Ask a targeted question only when a necessary choice cannot be grounded.

## Write and illustrate the operations

- For each operation, pair the starting view or state with the actual toolbar tab and command, the face or entities to select, the order of clicks, the input or relation, and the expected preview. Group related clicks on a page when the figure keeps them easy to follow.
- For a sketch, show how to open it and what to choose after clicking **Sketch**. Label the exact points or edges in the order the mouse acts on them. For a dimension, show what to click, where to place the dimension, and what to type. For a relation, identify each entity and the multi-selection gesture.
- For a feature, show the direction, end condition, input depth, and confirmation button. Use front/normal-to diagrams for actual sketch shapes and isometric views when they clarify which physical face to click. Mark the same feature or edge consistently across views.
- Put numbered interface details, sketch states, or previews beside the corresponding Chinese instructions. Use supplied or verified captures when available. Otherwise draw precise interface and geometry schematics, label them as 示意图, and preserve recognizable command labels. Match the numbering and values between prose and figures.

## Deliver the PDF

Use [references/illustrated-pdf.md](references/illustrated-pdf.md) for the page pattern and bundled Python PDF renderer. Use another suitable PDF workflow when the task needs a different layout. When the user asks only for an in-chat explanation, use the same click-by-click pattern there.

Render and review every page. Verify source dimensions, selected faces, units, labels, figure numbering, CJK text, and the final model checks. Include the expected drawing views, relevant feature checks (such as Fully Defined, symmetry, or hole count), and a reference volume check when the question supplies one. Label calculated checks as calculations and application measurements as measurements. Save the completed PDF in the user's file area where available and provide a clickable link.
