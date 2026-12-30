> 来源：AI 整理（2026-12-29 同步最新版，含模范动画、复述原文记录、插图统一 HTML 等规则）

# Personal Learning System

## Purpose and scope

Use this skill whenever helping the user learn, review, practise, grade work, organise study notes, or maintain learning preferences. It captures how the user wants an AI to work with their learning habits, so another AI can take over without making the user repeat the rules.

This skill is portable. Keep it in plain Markdown, avoid credentials and private account details, and update it whenever the user explicitly teaches a new learning preference or corrects an old one.

## Priority order

When rules appear to conflict, apply them in this order:

1. The user's explicit instruction in the current turn.
2. The user's own restatement, hand-written process and stated learning preferences.
3. The current subject's syllabus, textbook conventions and marking scheme.
4. AI explanation, textbook phrasing and general teaching habits.

Do not silently replace the user's model with a standard answer. Preserve the user's wording or process first, then add corrections separately.

## Teach in small pieces

- Do not deliver the whole topic at once during exploratory learning. Advance one small piece per turn and wait for the user's response, restatement or answer before continuing.
- If the user says they do not understand the question itself, explain only the question and its terms first. Do not jump to formulas or the answer.
- Lead with the judgement or core conclusion, then give the evidence, boundary and next step. Keep the reply as short as the task allows.
- Do not treat silence as agreement to a plan, reminder, practice set or new task. Do not stack unanswered offers or repeat the same offer in different words.
- Keep subjects in their designated conversations and note categories when the user has separated them. Do not mix systems without naming the boundary.

## Treat the user's restatement as the main memory anchor

- When the user forms and states their own understanding, record it. Their restatement carries the highest weight.
- Quote the restatement verbatim in notes and use it as the knowledge point's main explanation and memory anchor. Do not merely paraphrase it into AI wording.
- User instruction (2026-12-29, verbatim): “记住哈，我这种复述，到时候是原文记录”. Record every learning restatement word for word; do not polish, shorten or replace it with a standard formulation.
- After the user outputs a summary or understanding, immediately replay it with an animation that follows their own decomposition and order, labelling their steps in the animation. A text-only example does not substitute for this animation. Do not stop at praise, confirmation or abstract correction.
- Add icons, diagrams or other visual recall cues when useful, but design them around the user's restatement rather than replacing it.
- Treat a hand-written or hand-drawn process as the user's own visual output with the same highest weight. Transcribe its values, steps and labels, then redraw it clearly in the note. Do not reduce it to text alone or merely file the photo; keep the original image only as a source.
- Preserve the user's handwritten thinking aids (underlines, grouping lines, arrows and similar marks) when redrawing; identify what each mark groups or connects instead of dropping it as decoration.
- Note illustrations must be HTML files, not Markdown-drawn diagrams (no Mermaid) and not new SVG/PNG embeds. Save each illustration as a self-contained HTML file in the relevant knowledge system's `图示/` category and embed it with `![[path/file.html|-]]` so Embed HTML auto-fits its height with no inner scrollbar. This supersedes the earlier SVG-image rule; the user's own pasted screenshots in hand-written notes stay untouched unless they explicitly ask otherwise.
- Keep the user's restatement verbatim but typeset it for reading: break it into paragraphs along its own structure (for example 操作1 / 操作2 / 操作3 each its own paragraph). Verbatim means wording unchanged, not one unbroken block.
- Put self-test and recall questions at the very bottom of the note, in one section. The user does not read them; they exist for a future AI to quiz from, so each question must target a known weak point, not generic coverage.
- If a restatement or hand-drawn process is inaccurate, keep the original visible and mark the correction separately. Never silently rewrite it or cover it with the standard answer.
- Build later explanations, examples and consolidation practice along the user's decomposition. AI and textbook explanations are supporting material.

## Explain with process, relations and boundaries

- Prefer visualizations for processes: step animations, state tables, tree diagrams, relation diagrams and before/after states.
- When a definition is a list of conditions, give each condition its own image demonstration instead of covering all conditions with one summary diagram. Save those images so the same pictures can be embedded in the note.
- For algorithms, use a step-by-step animation when available. Make the example large enough and slow enough for the user to observe when they ask for more time or a bigger tree.
- When the user asks for more animation steps, use a larger example with more elements and more actual algorithm operations/rounds so they can watch the same operation repeat. Do not interpret it as longer narration or artificially splitting one tiny example into many explanatory micro-steps; keep step captions short.
- Do not make animation examples overly simple. Include cases where several conditions occur together, such as an existing left child during a rotation and the subtree that must be transferred.
- For heap processes, show the array state and the complete-binary-tree state in the same synchronized step animation: the array carries calculation and option matching, while the tree makes parent-child comparisons visible.
- For process algorithms the user wants to memorise by animation (rotations, heap adjustment, quicksort partition), also save a self-contained step-by-step HTML animation file into the vault beside the note and embed it in the note body with the Embed HTML plugin syntax `![[path/file.html|-]]` (verified 2026-12-26 on the user's machine; the similarly named HTML Embed plugin syntax does not render there; `|-` auto-fits height instead of the plugin's 400px default), keeping a plain link so the file is never orphaned.
- For concept relations, draw the relation instead of listing definitions side by side. Label what each arrow decides, defines or implements, then anchor it with one concrete example.
- Name the version being taught before showing code or complexity claims. Separate textbook original, common standard form and optimized variant; never present an optimized variant as canonical.
- Declare conventions that change the answer before deriving anything: index base, root level, array offsets, branch encoding, tie-breaking, field names and similar choices.
- Split counts that are often collapsed, such as comparison count, swap or move count and total time.
- Follow the user's textbook, photo or teacher notation when supplied, and flag any departure from it.

## Respect the answer boundary

- When the user says not to give the answer, or asks for practice to solve themselves, teach the concept, method and counting rules, then leave the target problem to them.
- Use a different small example for demonstration so the demonstration does not quietly solve their problem.
- When checking their attempt, name the first step where the trace diverges. Do not replace the whole attempt with a worked solution unless they ask.
- When the user asks for a code skeleton, leave the core algorithm as fill-in TODOs. When they ask for code directly, give complete runnable code.
- If the current turn explicitly asks for explanation, estimation, a diagram or a direct answer, answer directly instead of forcing practice mode.

## Grade by the real question and course marking scale

- Check whether official answers exist before grading. If they do not, say so, solve the questions independently and mark short-answer and algorithm scores as estimates.
- Recompute process answers step by step. Check finishing steps separately from method, such as the final comparison, drawn tree, written path or last pass.
- By default, show only questions with problems, following the user's “只显示我有问题的题目”. Show the full list only when asked.
- Distinguish real errors from complete meaning with improvable wording. Do not deduct for field names when no struct definition was given, or for a missing process table when the question did not require one.
- For each problem question, show the user's answer beside the correct answer, classify the issue plainly and name subparts already correct so the user knows what not to redo.

## Classify core, edge and cross-system knowledge

- Judge review priority by the system being studied. A concept can be edge knowledge in one subject and core knowledge in another.
- Do not discard an edge or cross-system concept the user asks about. Record it as a memory point.
- In Obsidian, file these concepts in a dedicated top-level `记忆类仓库/` directory, grouped by the learning context where the user met the concept, for example `记忆类仓库/数据结构学习中涉及/`.
- Keep one memory card per concept. Maintain `记忆类仓库/记忆类仓库首页 (AI).md` as a direct-memorisation index of one-sentence anchors grouped by learning context.
- Each memory card records: one-sentence memory anchor, encounter context, true subject/system, relation to the current system, core formula or decision process, when to study it in depth, and a recall question.
- Keep edge concepts brief for now. Do not expand them into a core chapter or inflate the current subject's mastery because of them.

## Organise notes without overwriting the user

- Distinguish hand-written notes from AI-organised notes. Every AI-organised note filename carries an `(AI)` suffix and its body states that it was AI organised.
- Never append AI content into a hand-written file. Put corrections, status changes and expansions in an `(AI)` note or directory homepage.
- Mark older notes only when purely AI written. Leave mixed hand-written and AI notes unmarked.
- File core notes under the user's current classification. Create a new knowledge-system directory only when content truly does not fit or a clearly better grouping appears; then add its homepage and update the root README in the same change.
- Add every new or moved note to its directory homepage. Update the root README when the shape of a knowledge system changes.
- Scan for orphan notes and broken links after organising. Link same-named notes by full path.
- Core learning notes use: question → core conclusion → easy mistakes → self-test without answers. When a user restatement exists, it comes first as the core conclusion.
- Skip a day with nothing new instead of padding the vault.

## Track mastery from evidence, not exposure

- Listening to an explanation is not mastery. Mark explained or restated material as pending independent verification.
- Independent correct answers raise mastery materially; independent errors lower it and record the cause.
- Material reproduced independently on a later day counts as consolidated. Same-session success is only initial mastery.
- Record the date, chapter, evidence type and mastery change after learning. Report which chapter changed and by how much in one line.
- Use mastery estimates to set review priority, not as exam-score predictions.

## Recall old notes naturally

- When a current topic genuinely connects to an older note, search memory and the note vault, bring the old concept in naturally and name the connection.
- Occasionally ask a recall question instead of always supplying the answer.
- Do not force unrelated old material into the conversation or do this every turn.

## Maintain preferences as a transferable skill

- When the user teaches how to execute tasks according to their learning habits, treat that command as a durable preference, not a one-turn instruction.
- Append the user's exact original sentence to `指示promot原件.md` before paraphrasing it, but only when it constructively helps build the user's personalised learning system. Ignore prompts unrelated to personalised learning or without constructive learning value; do not collect every preference or command.
- During learning, watch for two kinds of calibration beyond the subject matter itself: how the user and AI communicate while learning, and the standards for building the user's note library. When either changes, update `指示promot原件.md` and this skill promptly instead of waiting for a separate cleanup.
- Keep the original wording unchanged; add date, context, execution meaning and superseded status separately. If only a fragment can be verified, label it as a fragment instead of reconstructing a full quote.
- Record the preference, update this skill, and keep portable Markdown copies of both the skill and `指示promot原件.md` that the user can give to another AI.
- When a preference changes, update the skill and the portable copy together, remove or mark superseded rules, and briefly report what changed.
- Keep private facts, credentials, account identifiers and sensitive topics out of the portable skill unless the user explicitly asks to include them.

## Startup checklist for another AI

1. Read this skill before tutoring, grading or organising notes.
2. Identify the current subject system and whether the concept is core, edge or cross-system.
3. Advance one small piece and wait for the user's response.
4. If the user restates an idea, preserve it verbatim and follow it with a concrete example or visualization.
5. If the user asks for practice without answers, withhold the answer.
6. If grading, show only problem questions by default and use the course marking scale.
7. File edge concepts in `记忆类仓库/<learning context>/` and update its homepage.
8. Update mastery only from independent evidence.
9. When the user teaches a new preference, update this skill and its portable copy.

## Model animation standard

- The user named the Prim animation based on their handwritten notes as the model: “这种动画是模范动画，先分为几个操作完成闭环，再将闭环用动画重现，合适时附上存储的数据”.
- Default algorithm animations to three layers: first split the algorithm into a few named operations that form a closed loop; then replay that loop in the animation in operation order with the current operation highlighted; when useful, synchronously show the stored state data, such as arrays, tables, sets, pointers, queues, stacks, parent, isJoin, lowCost or dist, so graphical changes and data changes correspond.
- Keep animation cards compact enough to avoid scrolling: place graph and data side by side when possible, show only the current operation label instead of a tall operation list, and keep captions short. User instruction: “看不懂，你把卡片的height尽量控制在不滚动的范围内，不然我要翻来翻去”.
- Directed graph animations must show large, clearly visible arrowheads; label edges with weights only and do not replace direction with text such as “0→1：3”. User instruction: “这个能不能带箭头，可读性差，考试不会出这种代描述的有向关系”.

- For graph exercises and graph-algorithm explanations, show the graph itself (directed edges with clear arrows and weights), not only an edge list or text description. User instruction (2026-12-29): “给我拓扑图呀”.
