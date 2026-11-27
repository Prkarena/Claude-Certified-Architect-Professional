"""Rebalance answer positions in lesson quizzes so the correct answer isn't usually B.

For each question it reorders the options so correct answers land on evenly spread letters,
then rewrites every option letter mentioned in that question's explanation.
Deterministic (seeded by file name), so re-running gives the same result.

Usage: python3 tools/shuffle_answers.py lessons/1-domain2-models-prompting/1.2-messages-api.md [...]
"""

import random
import re
import sys

LETTERS = "ABCDE"
ARTICLE_USES = ("A measured", "A hard")  # sentences where "A" is the English word, not an option
TOKEN = re.compile(r"(?<![A-Za-z0-9`/])([A-E])(?![A-Za-z0-9`'/])")


def remap(text, mapping):
    protected = {}
    for i, phrase in enumerate(ARTICLE_USES):
        key = f"\x00{i}\x00"
        if phrase in text:
            protected[key] = phrase
            text = text.replace(phrase, key)
    text = TOKEN.sub(lambda m: mapping.get(m.group(1), m.group(1)), text)
    for key, phrase in protected.items():
        text = text.replace(key, phrase)
    return text


def main(path):
    lines = open(path).read().split("\n")
    rng = random.Random(path.split("/")[-1])

    # 1. find questions and their option lines
    questions = {}  # num -> list of option line indexes
    i = 0
    while i < len(lines):
        m = re.match(r"\*\*Q(\d+)\.", lines[i])
        if m and "<details>" not in lines[i]:
            num, opts = int(m.group(1)), []
            j = i + 1
            while j < len(lines) and not lines[j].startswith("**Q") and not lines[j].startswith("<details>") and not lines[j].startswith("---"):
                if re.match(r"- [A-E]\. ", lines[j]):
                    opts.append(j)
                j += 1
            questions[num] = opts
            i = j
        else:
            i += 1

    # 2. find answers: "**Qn: X.**" paragraphs, or "| n | X | ..." table rows
    answers = {}  # num -> (correct letters, list of line indexes holding its explanation)
    for idx, line in enumerate(lines):
        m = re.match(r"\*\*Q(\d+): ([A-E](?: and [A-E])?)\.\*\*", line)
        if m:
            span = [idx]
            k = idx + 1
            while k < len(lines) and lines[k].strip() and not lines[k].startswith("**Q") and not lines[k].startswith("</details>"):
                span.append(k)
                k += 1
            answers[int(m.group(1))] = (re.findall(r"[A-E]", m.group(2)), span)
        m = re.match(r"\| (\d+) \| ([A-E](?:, [A-E])?) \|", line)
        if m:
            answers[int(m.group(1))] = (re.findall(r"[A-E]", m.group(2)), [idx])

    # 3. target letters: spread single answers evenly across available letters
    singles = [q for q in sorted(questions) if q in answers and len(answers[q][0]) == 1]
    bag = []
    for q in singles:
        if not bag:
            bag = list(LETTERS[:4])
            rng.shuffle(bag)
        n_opts = len(questions[q])
        choice = next((b for b in bag if LETTERS.index(b) < n_opts), "A")
        bag.remove(choice) if choice in bag else None
        answers[q] = answers[q] + ([choice],)
    for q in sorted(questions):
        if q in answers and len(answers[q]) == 2:
            n = len(questions[q])
            answers[q] = answers[q] + (sorted(rng.sample(LETTERS[:n], len(answers[q][0]))),)

    # 4. apply permutations
    for q, opt_idx in questions.items():
        if q not in answers:
            continue
        correct, span, targets = answers[q]
        n = len(opt_idx)
        old = LETTERS[:n]
        wrong_old = [l for l in old if l not in correct]
        rng.shuffle(wrong_old)
        wrong_new = [l for l in old if l not in targets]
        mapping = dict(zip(correct, targets))
        mapping.update(zip(wrong_old, wrong_new))

        texts = {l: lines[opt_idx[k]][5:] for k, l in enumerate(old)}
        inverse = {v: k for k, v in mapping.items()}
        for k, l in enumerate(old):
            lines[opt_idx[k]] = f"- {l}. " + texts[inverse[l]]

        for s in span:
            line = lines[s]
            if line.startswith("|"):
                cells = line.split("|")
                cells[2] = " " + ", ".join(targets) + " "
                for c in range(4, len(cells)):
                    cells[c] = remap(cells[c], mapping)
                lines[s] = "|".join(cells)
            else:
                head = re.match(r"\*\*Q\d+: [^*]+\*\*", line)
                if head:
                    new_head = f"**Q{q}: " + " and ".join(targets) + ".**"
                    lines[s] = new_head + remap(line[head.end():], mapping)
                else:
                    lines[s] = remap(line, mapping)
        print(f"{path.split('/')[-1]} Q{q}: {'/'.join(correct)} -> {'/'.join(targets)}")

    open(path, "w").write("\n".join(lines))


if __name__ == "__main__":
    for p in sys.argv[1:]:
        main(p)
