"""Maintains abbreviations across the course.

For every lesson markdown file:
  1. Expands the FIRST use of each known abbreviation in normal prose, e.g. "SLA" -> "SLA (Service Level Agreement)".
     Code blocks, headings, mermaid diagrams, and inline `code` are skipped.
  2. Writes/refreshes a final "## 9. Abbreviations used in this lesson" section listing every abbreviation found.
Also regenerates GLOSSARY.md at the repo root with all terms.

Run from repo root:  python3 tools/abbreviations.py
Add new terms to TERMS below, then re-run.
"""

import pathlib
import re

# short form: (full form, one-line plain explanation)
TERMS = {
    "AI": ("Artificial Intelligence", "Software that performs tasks that normally need human intelligence, such as understanding language."),
    "LLM": ("Large Language Model", "An AI model trained on huge amounts of text that reads a prompt and writes a response. Claude is an LLM."),
    "API": ("Application Programming Interface", "A defined way for one program to call another. Your code calls Claude through the Claude API."),
    "SDK": ("Software Development Kit", "A ready-made library (e.g. the `anthropic` Python package) that makes calling an API easier."),
    "SLA": ("Service Level Agreement", "A promise about service quality, e.g. '95% of answers in under 2 seconds' or '99.9% uptime'. Breaking it can have business or contract consequences."),
    "RAG": ("Retrieval-Augmented Generation", "Looking up relevant documents first and giving them to the model, so it answers from your data instead of memory."),
    "CTO": ("Chief Technology Officer", "The executive responsible for a company's technology."),
    "CFO": ("Chief Financial Officer", "The executive responsible for a company's money and budgets."),
    "MTok": ("Million tokens", "The unit Claude prices are quoted in, e.g. '$2 / MTok' means $2 per 1,000,000 tokens."),
    "TTFT": ("Time To First Token", "How long until the first piece of the answer appears. It's what makes an app feel fast or slow."),
    "HTTP": ("HyperText Transfer Protocol", "The standard way programs send requests and responses over the web. Errors have numeric codes like 429."),
    "JSON": ("JavaScript Object Notation", "A simple text format for structured data, e.g. {\"amount\": 250}. Programs read it easily."),
    "XML": ("eXtensible Markup Language", "Text marked up with tags like <policy>...</policy>. Used in prompts to separate sections."),
    "ID": ("Identifier", "A unique name or number for something, e.g. a model ID like claude-sonnet-5-5."),
    "FAQ": ("Frequently Asked Questions", "A list of common questions and answers."),
    "GDPR": ("General Data Protection Regulation", "The European Union's law on personal data: consent, minimisation, the right to erasure, and more (Lesson 5.4)."),
    "HIPAA": ("Health Insurance Portability and Accountability Act", "US law protecting patients' health information (Lesson 5.4)."),
    "FedRAMP": ("Federal Risk and Authorization Management Program", "US government security approval for cloud services used by federal agencies (Lesson 5.4)."),
    "PII": ("Personally Identifiable Information", "Data that can identify a person: name, email, phone, ID number, address."),
    "VIP": ("Very Important Person", "A high-value customer who gets special treatment."),
    "TTL": ("Time To Live", "How long something stays stored before it expires, e.g. a cache entry living 5 minutes."),
    "HR": ("Human Resources", "The department that handles employees: hiring, pay, leave, policies."),
    "PDF": ("Portable Document Format", "A common file format for documents."),
    "DNS": ("Domain Name System", "The internet's address book that turns names like example.com into server addresses."),
    "TLS": ("Transport Layer Security", "The encryption that protects web traffic (the 's' in https)."),
    "UTC": ("Coordinated Universal Time", "The world's reference time zone."),
    "MCP": ("Model Context Protocol", "An open standard for connecting AI models to tools and data sources (Lesson 2.2)."),
    "CLI": ("Command-Line Interface", "A program you control by typing commands in a terminal."),
    "HITL": ("Human-In-The-Loop", "A design where a person reviews or approves the AI's output or action before it takes effect (Lesson 5.3)."),
    "CI": ("Continuous Integration", "Automatically building and testing code every time someone changes it."),
    "CoT": ("Chain-of-Thought", "Having the model reason step by step before answering (Lesson 1.3)."),
    "USD": ("United States Dollar", "US currency."),
    "CCAR-P": ("Claude Certified Architect – Professional", "The Anthropic certification this course prepares you for."),
    "A/B": ("two-version comparison", "Comparing two versions (A and B) on real or test traffic to see which performs better (Lesson 4.3)."),
    "UUID": ("Universally Unique Identifier", "A long random ID that is different every time, e.g. for a session."),
    "ms": ("milliseconds", "Thousandths of a second. 500 ms = half a second."),
}

# Domain shorthand used throughout (D1..D7) is explained once in each glossary.
DOMAIN_NOTE = ("D1 to D7", "Domain 1 to Domain 7", "The seven content areas of the CCAR-P exam, e.g. D2 = Claude Models, Prompting & Context Engineering. See CURRICULUM.md.")

ROOT = pathlib.Path(__file__).resolve().parent.parent
SECTION = "## 9. Abbreviations used in this lesson"


def pattern(short):
    return re.compile(r"(?<![\w/`-])" + re.escape(short) + r"s?(?![\w`-])")


def process(path):
    text = path.read_text()
    # drop any previous glossary section (it sits before the final "Next:" line)
    text = re.sub(r"\n+---\n\n" + re.escape(SECTION) + r".*?(?=\n(?:Next|Next phase):|\Z)", "\n", text, flags=re.S)

    lines = text.split("\n")
    in_code = False
    expanded, found = set(), set()
    for i, line in enumerate(lines):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.startswith(("#", "    ")):
            # terms inside diagrams and code aren't expanded, but still listed in the table
            stripped = re.sub(r"`[^`]*`", "", line)
            for short in TERMS:
                if pattern(short).search(stripped) and not stripped.lstrip().startswith(("import", "from", "print")):
                    found.add(short)
            continue
        if line.startswith(("Next", "|---")):
            # still record terms found in code/headings for the glossary? only prose counts
            continue
        # protect inline code spans and links' URLs
        parts = re.split(r"(`[^`]*`|\]\([^)]*\))", line)
        for j in range(0, len(parts), 2):
            seg = parts[j]
            for short, (full, _) in TERMS.items():
                pat = pattern(short)
                if not pat.search(seg):
                    continue
                found.add(short)
                if short in expanded:
                    continue
                m = pat.search(seg)
                after = seg[m.end():m.end() + 2 + len(full)]
                after = after.replace("*", "") + seg[m.end():m.end() + 6 + len(full)].replace("*", "")
                if full.lower() in after.lower() or full.lower() in seg[:m.start()].lower()[-len(full) - 3:]:
                    expanded.add(short)
                    continue
                plural = m.group(0).endswith("s") and not short.endswith("s")
                seg = seg[:m.end()] + f" ({full}{'s' if plural and not full.endswith('s') else ''})" + seg[m.end():]
                expanded.add(short)
            if re.search(r"\bD[1-7]\b", seg):
                found.add("D1 to D7")
            parts[j] = seg
        lines[i] = "".join(parts)
    text = "\n".join(lines)

    if found:
        rows = []
        for short in sorted(found, key=str.lower):
            if short == "D1 to D7":
                s, full, desc = DOMAIN_NOTE
            else:
                s, (full, desc) = short, TERMS[short]
            rows.append(f"| **{s}** | {full} | {desc} |")
        block = (f"\n\n---\n\n{SECTION}\n"
                 "| Short form | Full form | What it means |\n|---|---|---|\n" + "\n".join(rows) +
                 "\n\nAll terms: [GLOSSARY.md](" + ("../" * (len(path.relative_to(ROOT).parts) - 1)) + "GLOSSARY.md)\n")
        m = re.search(r"\n(Next|Next phase):", text)
        text = (text[:m.start()] + block + text[m.start():]) if m else text.rstrip("\n") + "\n" + block
    path.write_text(text)
    return found


def main():
    for p in sorted((ROOT / "lessons").rglob("*.md")):
        if p.name == "README.md":
            continue
        f = process(p)
        print(f"{p.relative_to(ROOT)}: {', '.join(sorted(f)) or '-'}")

    rows = [f"| **{s}** | {full} | {desc} |" for s, (full, desc) in sorted(TERMS.items(), key=lambda x: x[0].lower())]
    s, full, desc = DOMAIN_NOTE
    rows.append(f"| **{s}** | {full} | {desc} |")
    (ROOT / "GLOSSARY.md").write_text(
        "# Glossary of Abbreviations\n\n"
        "Every short form used in this course, with its full form and a plain explanation.\n"
        "Each lesson also lists the ones it uses in its final section.\n\n"
        "| Short form | Full form | What it means |\n|---|---|---|\n" + "\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
