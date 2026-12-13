# StoryScope findings and transfer limits

## Source

Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer, and John Wieting, *StoryScope: Investigating Idiosyncrasies in AI Fiction*, COLM 2026, arXiv:2604.03136v6 (10 August 2026). Code, prompts, model stories, and feature values: https://github.com/jenna-russell/storyscope.

This reference turns the paper into editing questions. It is not an AI detector, a quality score, or proof of human authorship.

## What the study measured

- 10,272 published English short stories from Books3. For each one, an LLM reverse-engineered a writing prompt, and five models wrote from it: Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2, and Kimi K2.5. That gives 61,608 stories with a mean length of 4,753 words.
- Each story was first reduced to a structured outline across ten narrative dimensions: agents, social network, events, plot, structure, setting, time, revelation, perspective, and style. An LLM compared the outlines across sources and proposed 304 closed-form features. Gemini 3 Flash then scored every story on every feature.
- Human vs AI detection, measured in macro-F1: narrative features without style reach 93.2, narrative + style 96.0, style alone 85.8, and the 30 core features alone 84.8. For six-way attribution, narrative features reach 68.4 and narrative + style 77.3.
- Classifiers trained on the raw text (ModernBERT, stylometric features, and TF-IDF) still separate human from AI stories at 99.7–99.9. Structural editing does not make text undetectable, so never promise that it does.
- The signal is spread across dimensions. No single dimension is enough on its own (the best, agents, reaches 80.2), and no single one is essential (removing any one costs at most 1.2 points).
- The result is stable on a length-matched subset (93.2 before and after matching). It does not differ significantly across six genres: mystery is hardest at 90.0 and historical fiction easiest at 96.2. It also holds after likely memorised stories are removed.
- Surface edits leave the structure in place. When clichés, redundant exposition, and purple prose were rewritten in 278 Gemini stories, narrative detection fell only from 95.5 to 93.9.

## The 30 core features

Rows marked 1–5 are scale means. Rows marked "ord." are means of ordinal codes. All other rows give the share of stories with that option. Each gap holds across all five models.

### Model stories over-explain meaning

| Feature | Human | AI | Editing question |
|---|---:|---:|---|
| Thematic explicitness and moralising (1–5) | 3.28 | 3.94 | Does the story embody its meaning or explain it? |
| Moral or philosophical weighting (1–5) | 3.26 | 3.68 | Is the moral question louder than the events have earned? |
| Thematic unity (1–5) | 4.41 | 4.74 | Does every subplot and flourish point at the same theme? |
| Narrator comments on the theme | 52% | 77% | Does the narrator state the lesson, typically at the end? |
| Dialogue used for philosophical debate | 34% | 59% | Are characters discussing the theme instead of wanting things from each other? |
| References are vague echoes | 50% | 72% | Does an allusion point at "an old story" instead of naming one? |

### Model stories render emotion through body, senses, and setting

| Feature | Human | AI | Editing question |
|---|---:|---:|---|
| Emotion mainly through the body | 38% | 81% | Is fear a tight chest and cold sweat by default? |
| Smell among the dominant senses | 57% | 82% | Does the scent change anything in the scene? |
| Setting mirrors inner state (1–5) | 3.58 | 4.07 | Do weather and light match the mood automatically? |
| Nature or ecology emphasis (1–5) | 2.83 | 3.21 | Is nature there for the story or as backdrop? |
| Sensory density (1–5) | 3.66 | 3.93 | Is every scene filled with sensory detail? |
| Depth of interior access (1–5) | 3.67 | 3.93 | Does the narration report every thought? |

### Model stories streamline structure

| Feature | Human | AI | Editing question |
|---|---:|---:|---|
| One continuous causal chain (1–5) | 3.92 | 4.20 | Does each event cause the next with nothing outside the line? |
| Resolution by the protagonist's choice | 46% | 69% | Is there room for outside conditions, shared responsibility, or loss? |
| Resolution by internal understanding or acceptance | 27% | 47% | Has an insight replaced an event? |
| No subplot | 57% | 79% | At this length, would a second line of pressure deepen the first? |
| Central character introduced by appearance | 30% | 52% | Could they enter through speech or action instead? |
| Opening places the reader in a physical setting (ord.) | 2.12 | 2.33 | Does the story open on the room instead of the pressure? |
| Fine-grained physical space (ord.) | 2.27 | 2.53 | Is the room mapped more carefully than the scene needs? |
| Investment built before the threat (1–5) | 2.76 | 2.99 | Is the set-up long before anything is at risk? |

### Human stories reach outside the page, bend time, and vary more

| Feature | Human | AI | Careful use |
|---|---:|---:|---|
| Explicit named reference to a real text or author | 47% | 24% | Name it only when it is natural and verifiable. |
| Balance of explicit and implicit references | 37% | 16% | Make an allusion carry meaning, not decoration. |
| Fourth-wall permeability (ord.) | 0.67 | 0.39 | Only when the narrator has a reason to know the reader is there. |
| Direct reader address (ord.) | 0.28 | 0.07 | Rare in both; never a default. |
| A surprise forces earlier scenes to be reread (1–5) | 3.28 | 2.95 | Plant what the reveal will reframe. |
| Chronological discontinuity (1–5) | 2.40 | 2.12 | Small gap: most human stories are chronological too. |
| Time jumps used to delay a disclosure (1–5) | 1.96 | 1.68 | Only when the delay changes what the reader understands. |
| Flashback or flash-forward intensity (1–5) | 2.58 | 2.31 | Only when the past changes the present scene's meaning. |
| Variety of locations (ord.) | 1.34 | 1.08 | Move when the story moves. |
| Dialogue share of the text (1–5) | 2.95 | 2.70 | Let scenes play out in speech when people are in conflict. |
| Subplot that parallels the theme | 42% | 21% | Add one only when length and central pressure support it. |
| Morally ambivalent protagonist | 59% | 38% | Ground ambiguity in a real conflict of interests. |
| Emotion named directly | 29% | 8% | A plain "she was afraid" is allowed; "show, don't tell" is not absolute. |

Reading the numbers:

- The paper's prose reports the fourth-wall and reader-address results as 67% vs 39% and 28% vs 7%, but its Table 16 marks both as ordinal means. Do not quote them as percentages.
- The time features differ by about 0.3 points on a 1–5 scale. A flashback is one option, not a fix. Gemini, for example, uses frequent flashbacks.
- The paper gives two examples. A human mystery might open at the funeral and spiral back through decades, where a model tells it from the first clue to the reveal. Where a human writes that a character "felt afraid", a model gives a tightening chest, cold sweat, and dimming lamplight.

## Features concentrated in human stories

Beyond the core set, the features most specific to human stories include introducing the central character in dialogue, a single focal character, revelations held back toward the end, and ambition that crosses genre lines.

## Model fingerprints: check your own family

Each model also had habits of its own. If you belong to one of these model families, read its row as questions about your draft. The study tested specific versions from late 2025 and early 2026, and newer versions may differ, so never turn a row into a fixed repair recipe.

| Family (tested version) | Elevated habits |
|---|---|
| Claude (Sonnet 4.6) | The flattest event escalation of all six sources; the most uniform narrative voice; endings with an epilogue or flash-forward; quiet endings rather than "avalanche" endings; no dream or vision sequences; continuing genre conventions rather than bending them (62% vs 39–56%); uncanny or haunted setting moods. |
| GPT (GPT-5.4) | Gossip or rumour driving the plot (64% vs 44–55%); a narrator looking back from years or decades later; subverting expectations more than other models (41% vs 27–36%); little habitual narration ("every morning she would…"); partial or ambiguous reconciliations; large casts. |
| Gemini (3 Flash) | The tidiest endings and long denouements; bleak, oppressive settings (88%); a protagonist whose social circle widens; siege or ordeal plots; mostly direct speech; characters introduced by appearance; frequent flashbacks. |
| DeepSeek (V3.2) | Crucial context front-loaded; emotion shown through behaviour; backstory spread evenly through the story. |
| Kimi (K2.5) | Few distinctive habits; characters introduced in action; openings in medias res; the generic centre of the model cluster. |

Questions for Claude: Does pressure actually rise from scene to scene? Would the story land harder if it ended before the epilogue? Does any choice bend the genre's expectations, or does every beat arrive where the reader expects it?

Questions for GPT: Is the rumour doing work, or is it the default engine? Does the retrospective frame add something that a closer narration would not?

## Rarity is not a target

The paper measures rarity as distance from similar stories in the feature space. The mean rarity percentile is 0.71 for human stories and 0.49 for model stories (Cohen's d 0.83). The human story was the rarest of the six versions of its prompt 57.8% of the time. The distributions still overlap widely: the rarest 1% of test stories contains 42 human and 41 model stories. The authors chose rarity as a proxy for originality; it is not a measure of quality. Do not imitate it with random events, pointless breaks in chronology, or eccentric vocabulary.

## Borrow the method, not only the tables

1. **Audit an outline, not the prose.** After drafting, write a private outline with the paper's fields:
   - characters, each with a role and with emotion and motivation trajectories;
   - relationships;
   - the event sequence and its causal links;
   - the plot: themes, summary, moral, central conflict, and arc;
   - settings;
   - time: structure, flashbacks, and jumps;
   - revelation: what is withheld, what surprises occur, and when;
   - point of view and focalisation.

   When the authors compared raw stories, the differences they found were mostly stylistic. When they compared outlines, the differences were structural: only 6 of the top 20 features overlapped. Reading the prose draws attention to wording.
2. **Check one dimension at a time.** Scoring every feature in a single pass left about a third of them unanswered, mostly revelation and time. Scoring one dimension per pass covered 95%. Revelation and time should not drop off the end of the check.
3. **Run the moral-field test.** If you can fill the outline's `moral` field by quoting a sentence of narration or dialogue, the story states its lesson. Either the field stays empty or the reader can infer what goes in it.
4. **Treat a brief's theme as intent, not text.** The study's prompts named the arc ("forever altering her perspective on the living and the dead"). When a brief states the theme, keep it as private direction and do not transcribe it into narration. This is an inference from the prompt design, not a tested result.
5. **Change structure first and surface last.** Edits to clichés and purple prose barely moved the structural profile. If a draft reads as generic, change agency, causality, time, revelation, or the ending before you touch the words.

## Transfer principle

1. Settle the genre contract and the intent first.
2. Name at most two or three dominant defaults that do not fit this piece.
3. Change structure before wording.
4. Make every change add a function to the scene, the argument, or the voice.
5. Do not invert the tables and force every human-leaning feature into one story; that only creates a new template.

## Beyond fiction: hypotheses only

The study tested long fiction only. Three patterns may carry over to personal essays, speeches, and narrative nonfiction, where they are worth checking as questions: an ending that states the lesson, an allusion that never names its source, and a single tidy line from cause to effect where real events had several. Do not cite StoryScope as evidence about nonfiction.

## Validity limits

- The corpus is English, long-form, published fiction from one source (Books3). The human stories may have passed through editors; the model stories are single generations.
- An LLM reverse-engineered the prompts from the human stories, and the prompts include theme, synopsis, and style direction. Gemini, DeepSeek, and Kimi wrote about half the requested length (around 3,000 words against a target of about 6,000). Claude came closest to the target.
- LLMs discovered and scored the features. Human validation covered 12 stories and 240 items with two annotators: human–model agreement was κ 0.84, and human–human agreement was κ 0.74.
- "Style-free" means that 47 style-related features were excluded. The scorer still read the full text.
- The fingerprints describe five specific model versions and may not survive version changes.
- The genre analysis covers only the six categories with enough examples.

Use StoryScope as a lens on structural uniformity. It is not a rulebook and not a detector.
