#!/usr/bin/env python3
"""Surface repeated patterns and channel friction in English prose.

This heuristic is not an AI detector and does not rewrite text. It gives an
editor a second look at visible scaffolds, stock phrases, rhythm, and claims.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


WORD_RE = re.compile(
    r"(?:(?:[$€£]\s?|(?:USD|EUR|GBP)\s*)?\d+(?:[.,:]\d+)*(?:[-–][A-Za-z0-9]+)*|"
    r"[A-Za-z]+(?:['’][A-Za-z]+)*(?:-[A-Za-z]+)*)"
)
SENTENCE_RE = re.compile(r"[^.!?…]+[.!?…]*", re.MULTILINE)
SIGNPOST_RE = re.compile(
    r"(?:^|[.!?…]\s+)(?:[\"“'‘(—-]\s*)?"
    r"(however|moreover|furthermore|in addition|on the other hand|therefore|"
    r"that said|with that in mind|ultimately|in conclusion|to summarize|"
    r"importantly|crucially|the (?:real|main) (?:question|issue))\b",
    re.IGNORECASE | re.MULTILINE,
)
CONTRAST_RE = re.compile(
    r"\b(?:it(?:'s| is) not\b|not only\b|the (?:real|main) (?:question|issue)\b|"
    r"what (?:really )?matters is\b|rather than\b)",
    re.IGNORECASE,
)

PATTERNS = {
    "explicit theme or conclusion": re.compile(
        r"\b(?:this (?:shows|teaches|reminds) us|the lesson (?:is|here)|"
        r"the moral (?:is|of)|at its core|in conclusion|as we have seen|ultimately)\b",
        re.IGNORECASE,
    ),
    "body-emotion shorthand": re.compile(
        r"\b(?:heart (?:pounded|raced|hammered)|breath caught|throat tightened|"
        r"stomach (?:dropped|twisted)|blood ran cold|hands? trembled|"
        r"chest (?:tightened|constricted)|jaw (?:clenched|tightened)|pulse (?:quickened|raced)|"
        r"breath hitched|swallowed hard|cold sweat|"
        r"let out a breath (?:he|she|they) didn't know)\b",
        re.IGNORECASE,
    ),
    "high-visibility comparison": re.compile(r"\b(?:as if|as though)\b", re.IGNORECASE),
    "stock generic prose": re.compile(
        r"\b(?:in today's fast-paced world|in an ever-evolving (?:world|landscape)|"
        r"it is important to note|whether you're .{0,45} or .{0,45}|let's dive in|"
        r"delve into|navigate the complexities|a testament to|a tapestry of|"
        r"in the realm of)\b",
        re.IGNORECASE,
    ),
    "corporate filler": re.compile(
        r"\b(?:at this point in time|in order to|with regard to|going forward|"
        r"utilize|leverage synergies|best-in-class solution)\b",
        re.IGNORECASE,
    ),
}

EMAIL_PATTERNS = {
    "generic email opening": re.compile(
        r"\b(?:i hope this (?:email|message) finds you well|i wanted to reach out|"
        r"i am writing to inform you that|i trust you are doing well)\b",
        re.IGNORECASE,
    ),
    "thanks in advance": re.compile(r"\bthanks? in advance\b", re.IGNORECASE),
    "content-free follow-up": re.compile(
        r"\b(?:just (?:following|checking|circling) (?:up|back)|gentle reminder|"
        r"bumping this to the top of your inbox|did you see my last email)\b",
        re.IGNORECASE,
    ),
}

SALES_PATTERNS = {
    "stock sales language": re.compile(
        r"\b(?:take (?:your|the) .{0,35} to the next level|unlock your (?:full )?potential|"
        r"game-changing|revolutionary solution|cutting-edge|seamless experience|"
        r"transform the way you|supercharge your|don't miss out|once-in-a-lifetime)\b",
        re.IGNORECASE,
    ),
    "pressure or urgency signal": re.compile(
        r"\b(?:act now|last chance|final opportunity|before it's too late|"
        r"today only|for a limited time only|while supplies last|don't wait|"
        r"spots? (?:are )?filling fast)\b",
        re.IGNORECASE,
    ),
    "absolute or guarantee signal": re.compile(
        r"(?:100\s*%|\b(?:guaranteed results?|zero risk|risk-free|never fails?|"
        r"works every time|the (?:best|fastest|safest) on the market)\b)",
        re.IGNORECASE,
    ),
    "synthetic empathy": re.compile(
        r"\b(?:we know (?:exactly )?how (?:hard|frustrating|overwhelming)|"
        r"we understand your pain|we've all been there)\b",
        re.IGNORECASE,
    ),
}

# Surface proxies for StoryScope core features (narrator states the theme, internal-acceptance
# resolution, epilogue endings, olfactory imagery). Thresholds are editorial, not from the paper.
FICTION_PATTERNS = {
    "stated lesson": re.compile(
        r"\b(?:(?:understood|realized|realised|learned|learnt)(?: now| then| at last| finally)? (?:that|what|how)|"
        r"for the first time in|that was the (?:thing|truth|lesson|point)|"
        r"some things (?:can't|cannot|couldn't|could not)|maybe that was (?:enough|the point|all))\b",
        re.IGNORECASE,
    ),
    "epilogue or retrospective": re.compile(
        r"(?:^\s*epilogue\b|\b(?:(?:years|months|decades|weeks) later|(?:a|one) (?:year|month|decade) later|"
        r"looking back|in the years that followed|would (?:later|never forget|always remember)))",
        re.IGNORECASE | re.MULTILINE,
    ),
    "scent cue": re.compile(
        r"\b(?:smell(?:s|ed|ing)?|scent(?:s|ed)?|odou?rs?|aromas?|reek(?:s|ed|ing)?|stench|whiffs?|fragrance)\b",
        re.IGNORECASE,
    ),
}
QUOTED_RE = re.compile(r"“[^”]*”|\"[^\"\n]*\"")

GENERIC_HEADING_RE = re.compile(
    r"^(?:introduction|conclusion|overview|details|learn more|why it matters|"
    r"summary|final thoughts|wrapping up)[?!.:]*$",
    re.IGNORECASE,
)
NUMBER_CLAIM_RE = re.compile(
    r"(?<!\w)(?:(?:[$€£]|USD|EUR|GBP)\s?\d+(?:,\d{3})*(?:\.\d+)?|"
    r"\d+(?:[.,]\d+)?(?:[-–]\d+(?:[.,]\d+)?)?\s*[-–]?\s*(?:%|x|times?|"
    r"business\s+days?|days?|hours?|minutes?|weeks?|months?|years?|customers?|"
    r"users?|companies?|employees?|points?)(?=\W|$))",
    re.IGNORECASE,
)
NUMBER_WORD = (
    r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
    r"thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|"
    r"thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million)"
)
WRITTEN_NUMBER_CLAIM_RE = re.compile(
    rf"\b{NUMBER_WORD}(?:-{NUMBER_WORD})?(?:\s+(?:hundred|thousand|million))?"
    r"\s*[-–]?\s*(?:business\s+days?|days?|hours?|minutes?|weeks?|months?|years?|"
    r"customers?|users?|companies?|employees?|points?|times?)\b",
    re.IGNORECASE,
)
CTA_PATTERNS = {
    "purchase": re.compile(r"\b(?:buy now|add to cart|place (?:your )?order|checkout)\b", re.IGNORECASE),
    "trial or signup": re.compile(
        r"\b(?:start (?:your |the )?(?:free )?(?:\d+(?:-day)?\s+)?trial|"
        r"try (?:it )?free|sign up|get started)\b",
        re.IGNORECASE,
    ),
    "meeting": re.compile(
        r"\b(?:book (?:a )?(?:live )?(?:demo|call)|"
        r"schedule (?:a )?(?:live )?(?:demo|call|meeting)|reserve (?:a )?time|"
        r"choose (?:a )?time|would .{1,40} work(?: for you)?)\b",
        re.IGNORECASE,
    ),
    "quote or contact": re.compile(
        r"\b(?:request (?:a )?(?:quote|proposal|estimate)|get (?:an? )?(?:quote|estimate)|"
        r"contact (?:us|sales)|"
        r"talk to sales)\b",
        re.IGNORECASE,
    ),
    "fit": re.compile(
        r"\b(?:check compatibility|compare plans|see plan details|check (?:your )?fit)\b",
        re.IGNORECASE,
    ),
    "content": re.compile(
        r"\b(?:download (?:the )?|watch (?:the )?(?:\d+(?:-minute)?\s+)?demo|"
        r"see (?:a |the )?sample report|view (?:the )?(?:sample|report|comparison)|"
        r"get (?:the )?sizing guide|read (?:the )?(?:guide|report))\b",
        re.IGNORECASE,
    ),
}


def read_text(source: str) -> str:
    if source == "-":
        return sys.stdin.read()
    return Path(source).read_text(encoding="utf-8-sig")


def without_code_and_link_targets(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"https?://[^\s)>]+", " ", text)


def clean_markdown_line(line: str) -> str:
    line = re.sub(r"^\s{0,3}(?:[-+*]|\d+[.)])\s+", "", line)
    line = re.sub(r"^\s{0,3}>\s?", "", line)
    return re.sub(r"[*_~`]+", "", line)


def visible_text(text: str) -> str:
    text = without_code_and_link_targets(text)
    lines = [re.sub(r"^\s{0,3}#{1,6}\s+", "", line) for line in text.splitlines()]
    return "\n".join(clean_markdown_line(line) for line in lines)


def prose_only(text: str) -> str:
    text = without_code_and_link_targets(text)
    lines = [line for line in text.splitlines() if not line.lstrip().startswith("#")]
    return "\n".join(clean_markdown_line(line) for line in lines)


def coefficient(values: list[int]) -> float | None:
    if len(values) < 2 or statistics.mean(values) == 0:
        return None
    return statistics.pstdev(values) / statistics.mean(values)


def find_numeric_claims(text: str) -> list[str]:
    hits: list[tuple[int, str]] = []
    for pattern in (NUMBER_CLAIM_RE, WRITTEN_NUMBER_CLAIM_RE):
        hits.extend((match.start(), match.group(0)) for match in pattern.finditer(text))
    return [value for _, value in sorted(hits)]


def audit(text: str, mode: str = "general") -> dict[str, object]:
    visible = visible_text(text)
    prose = prose_only(text)
    words = WORD_RE.findall(visible)
    sentences = [part.strip() for part in SENTENCE_RE.findall(prose) if WORD_RE.search(part)]
    paragraphs = [
        part.strip()
        for part in re.split(r"\n\s*\n", prose)
        if len(WORD_RE.findall(part)) >= 3
    ]
    sentence_lengths = [len(WORD_RE.findall(sentence)) for sentence in sentences]
    paragraph_lengths = [len(WORD_RE.findall(paragraph)) for paragraph in paragraphs]

    openings: list[str] = []
    for sentence in sentences:
        found = WORD_RE.findall(sentence.lower())
        if found:
            openings.append(found[0])
    repeated_openings = {
        word: count
        for word, count in Counter(openings).most_common()
        if count >= 3
    }

    signposts = [match.group(1) for match in SIGNPOST_RE.finditer(prose)]
    pattern_counts = {name: len(pattern.findall(visible)) for name, pattern in PATTERNS.items()}
    channel_pattern_counts: dict[str, int] = {}
    numeric_claims: list[str] = []
    cta_types: list[str] = []
    cta_count = 0
    contrast_count = len(CONTRAST_RE.findall(visible))
    word_count = len(words)
    question_count = visible.count("?")
    exclamation_count = visible.count("!")

    headings = [
        match.group(1).strip()
        for match in re.finditer(r"^#{1,6}\s+(.+?)\s*$", text, re.MULTILINE)
    ]
    generic_headings = [heading for heading in headings if GENERIC_HEADING_RE.fullmatch(heading)]
    subject_match = re.search(r"^Subject\s*:\s*(.+?)\s*$", text, re.IGNORECASE | re.MULTILINE)
    subject = subject_match.group(1).strip() if subject_match else None
    subject_words = len(WORD_RE.findall(subject)) if subject else None
    subject_chars = len(subject) if subject else None
    first_paragraph_words = len(WORD_RE.findall(paragraphs[0])) if paragraphs else 0

    if mode in {"blog", "sales"}:
        numeric_claims = find_numeric_claims(visible)

    warnings: list[str] = []
    if word_count < 500 and contrast_count > 2:
        warnings.append(
            f"Short text contains {contrast_count} visible contrast/scaffold moves; keep the strongest one or two."
        )
    if word_count < 500 and len(signposts) > 2:
        warnings.append(
            f"Short text contains {len(signposts)} sentence-opening signposts; rebuild the weaker transitions."
        )
    if repeated_openings:
        summary = ", ".join(f"{word}={count}" for word, count in repeated_openings.items())
        warnings.append(f"Repeated sentence openings: {summary}.")
    if pattern_counts["body-emotion shorthand"] > max(2, round(word_count / 250)):
        warnings.append("Body-emotion shorthand is dense; vary how emotion enters the prose.")
    if pattern_counts["explicit theme or conclusion"] > 2:
        warnings.append("Theme or conclusion markers repeat; look for interpretation the reader can do.")
    if pattern_counts["stock generic prose"] > 1:
        warnings.append("Several stock generic phrases appear; replace the underlying generic claims with specific thought.")

    sentence_cv = coefficient(sentence_lengths)
    paragraph_cv = coefficient(paragraph_lengths)
    if len(sentence_lengths) >= 8 and sentence_cv is not None and sentence_cv < 0.28:
        warnings.append("Sentence lengths are unusually uniform; listen for thought-driven rhythm.")
    if len(paragraph_lengths) >= 4 and paragraph_cv is not None and paragraph_cv < 0.22:
        warnings.append("Paragraph lengths are unusually uniform; reconsider boundaries by function.")

    if mode == "email":
        channel_pattern_counts = {
            name: len(pattern.findall(visible)) for name, pattern in EMAIL_PATTERNS.items()
        }
        if word_count > 250:
            warnings.append("Email exceeds 250 words; check for a second purpose or decision-irrelevant context.")
        if question_count > 3:
            warnings.append(f"Email has {question_count} question marks; clarify the dominant ask and reply path.")
        if subject and (subject_words and subject_words > 9 or subject_chars and subject_chars > 60):
            warnings.append(
                f"Subject is {subject_words} words/{subject_chars} characters; test whether it can be shorter without losing clarity."
            )
        if channel_pattern_counts["generic email opening"]:
            warnings.append("Generic email opening found; consider beginning with genuine context or purpose.")
        if channel_pattern_counts["thanks in advance"]:
            warnings.append("'Thanks in advance' appears; a pressure-free or earned thank-you may fit better.")
        if channel_pattern_counts["content-free follow-up"]:
            warnings.append("Follow-up language may add no value; add new context, evidence, or an easier reply path.")

    dialogue_share = None
    if mode == "fiction":
        ending = visible[int(len(visible) * 0.8):]
        channel_pattern_counts = {
            name: len(pattern.findall(visible)) for name, pattern in FICTION_PATTERNS.items()
        }
        quoted_words = sum(len(WORD_RE.findall(quote)) for quote in QUOTED_RE.findall(prose))
        dialogue_share = round(quoted_words / word_count, 2) if word_count else 0
        lesson_in_ending = len(FICTION_PATTERNS["stated lesson"].findall(ending))
        if lesson_in_ending:
            warnings.append(
                f"The final fifth has {lesson_in_ending} realisation/lesson cue(s); check whether the narrator "
                "states what the reader could infer, or resolves through private acceptance."
            )
        if FICTION_PATTERNS["epilogue or retrospective"].search(ending):
            warnings.append(
                "The ending jumps forward or looks back; keep the epilogue only if it changes the story's meaning."
            )
        if channel_pattern_counts["scent cue"] > max(2, round(word_count / 500)):
            warnings.append(
                f"Scent cues are dense ({channel_pattern_counts['scent cue']}); keep the ones that change a scene."
            )

    if mode == "blog":
        if word_count > 700 and len(headings) <= 1:
            warnings.append("Long blog has no informative subheadings; check selective-reading structure.")
        if generic_headings:
            warnings.append(
                "Generic headings: " + ", ".join(generic_headings) + ". Name the section's specific content."
            )
        if first_paragraph_words > 140:
            warnings.append(
                f"Opening paragraph is {first_paragraph_words} words; the answer, scope, or stakes may need to appear earlier."
            )
        if numeric_claims:
            warnings.append(
                f"Found {len(numeric_claims)} numerical or measurable expressions; verify source, period, population, and baseline."
            )

    if mode == "sales":
        channel_pattern_counts = {
            name: len(pattern.findall(visible)) for name, pattern in SALES_PATTERNS.items()
        }
        cta_types = [name for name, pattern in CTA_PATTERNS.items() if pattern.search(visible)]
        cta_count = sum(len(pattern.findall(visible)) for pattern in CTA_PATTERNS.values())
        if channel_pattern_counts["stock sales language"]:
            warnings.append("Stock sales language found; replace it with offer-specific mechanism, proof, or terms.")
        if channel_pattern_counts["pressure or urgency signal"]:
            warnings.append("Urgency/pressure language found; verify a live deadline or inventory source and preserve choice.")
        if channel_pattern_counts["absolute or guarantee signal"]:
            warnings.append("Absolute/guarantee signal found; match the claim exactly to evidence and conditions.")
        if channel_pattern_counts["synthetic empathy"]:
            warnings.append("Generic empathy language found; remove it or ground it in real customer evidence.")
        if numeric_claims:
            warnings.append(
                f"Found {len(numeric_claims)} numerical or measurable expressions; verify source, period, population, and baseline."
            )
        if len(cta_types) > 1:
            warnings.append(
                "Multiple CTA types compete: " + ", ".join(cta_types) + ". Choose one primary next step."
            )
        if cta_count == 0:
            warnings.append("No clear CTA found; if the copy expects action, state one stage-appropriate next step.")
        elif word_count >= 300 and cta_count == 1:
            warnings.append(
                "Long sales copy contains one CTA; if this is a landing page, consider closing with the same primary CTA."
            )
        if exclamation_count > 2:
            warnings.append(f"Sales copy contains {exclamation_count} exclamation marks; check pressure and synthetic excitement.")

    return {
        "mode": mode,
        "words": word_count,
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "mean_sentence_words": round(statistics.mean(sentence_lengths), 1) if sentence_lengths else 0,
        "sentence_length_cv": round(sentence_cv, 2) if sentence_cv is not None else None,
        "paragraph_length_cv": round(paragraph_cv, 2) if paragraph_cv is not None else None,
        "contrast_scaffold_count": contrast_count,
        "signpost_openings": signposts,
        "pattern_counts": pattern_counts,
        "channel_pattern_counts": channel_pattern_counts,
        "numeric_claims": numeric_claims,
        "cta_types": cta_types,
        "cta_count": cta_count,
        "headings": headings,
        "generic_headings": generic_headings,
        "subject": subject,
        "subject_words": subject_words,
        "subject_chars": subject_chars,
        "question_marks": question_count,
        "exclamation_marks": exclamation_count,
        "repeated_sentence_openings": repeated_openings,
        "dialogue_share": dialogue_share,
        "warnings": warnings,
    }


def print_text(result: dict[str, object]) -> None:
    print(
        f"mode: {result['mode']} | {result['words']} words | {result['sentences']} sentences | "
        f"{result['paragraphs']} paragraphs | mean {result['mean_sentence_words']} words/sentence"
    )
    print(f"contrast/scaffold moves: {result['contrast_scaffold_count']}")
    signposts = result["signpost_openings"]
    print("sentence-opening signposts: " + (", ".join(signposts) if signposts else "none"))
    for name, count in result["pattern_counts"].items():
        print(f"{name}: {count}")
    for name, count in result["channel_pattern_counts"].items():
        print(f"{name}: {count}")
    if result["subject"]:
        print(f"subject: {result['subject_words']} words / {result['subject_chars']} characters")
    if result["dialogue_share"] is not None:
        print(f"dialogue share (quoted words): {result['dialogue_share']}")
    warnings = result["warnings"]
    if warnings:
        print("\nEditorial warnings:")
        for warning in warnings:
            print(f"- {warning}")
    else:
        print("\nNo prominent mechanical-pattern warning. Meaning and voice still need editorial review.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="UTF-8 text or Markdown file; use - for stdin")
    parser.add_argument(
        "--mode",
        choices=("general", "email", "blog", "sales", "fiction"),
        default="general",
        help="enable channel-specific warnings",
    )
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()
    result = audit(read_text(args.source), mode=args.mode)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_text(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
