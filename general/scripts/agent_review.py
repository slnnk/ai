"""Local evidence for daily review. Never change instructions or read transcripts."""
from collections import defaultdict
from hashlib import sha256
import re

from kb_find import markdown_headings
from kb_lint import AGENTS_MAX_BYTES


POLICIES = ('AGENTS.md', 'general/knowledge/README.md',
            'general/skills/agent-learning/SKILL.md',
            'general/skills/agent-learning/references/operations.md')


def local_text(root, path):
    """Missing or unreadable optional inputs must not disable the daily task review."""
    try:
        path = path.resolve(strict=True)
        path.relative_to(root.resolve())
        if path.is_file() and path.stat().st_size <= 1024 * 1024:
            return path.read_text()
    except (OSError, ValueError, RuntimeError):
        pass
    return None


def rule_blocks(lines):
    """Compare prose paragraphs and individual list items, excluding examples in fences."""
    fence = None
    words = []
    start = 0
    for number, line in enumerate([*lines, ''], 1):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
        skip = marker or not line.strip() or line.lstrip().startswith(('#', '|', '>'))
        item = re.match(r'^\s*(?:[-+*]|\d+\.)\s+', line)
        if skip or item:
            if len(words) >= 12:
                yield sha256(' '.join(words).encode()).hexdigest(), start
            words = []
        if not skip:
            if not words:
                start = number
            words.extend((line[item.end():] if item else line).split())


def broad_sections(lines, instructions):
    """Find section reads that also return separately triggered rules."""
    targets = set(re.findall(r'"([^"\n]+)"', instructions))
    headings = list(markdown_headings(lines))
    for i, (start, depth, title, anchor) in enumerate(headings):
        if title not in targets:
            continue
        children = []
        end = len(lines)
        for pos, level, child, key in headings[i + 1:]:
            if level <= depth:
                end = pos
                break
            if child in targets:
                children.append(key)
        if children:
            yield dict(kind='section-scope', anchor=anchor, lines=end - start,
                       direct_lines=headings[i + 1][0] - start, nested=children)


def weekly_reads(root):
    """Reuse the weekly top-five summary. Return line references, never note names."""
    folder = root / 'personal/usage'
    try:
        latest = max((p for p in folder.iterdir() if re.fullmatch(r'\d{4}-\d\d-\d\d\.txt', p.name)),
                     default=None)
    except OSError:
        return None, []
    text = local_text(root, latest) if latest else None
    if not text:
        return None, []
    lines = text.splitlines()
    if not any(line.startswith('Knowledge-base access (') for line in lines):
        return None, []
    source = str(latest.relative_to(root))
    summary = dict(source=source, incomplete=any('coverage is incomplete' in s for s in lines))
    reads = []
    for number, line in enumerate(lines, 1):
        found = re.fullmatch(r'  (codex|claude) (repeated KB read groups|large command results): (\d+) \(.*\)', line)
        if found and int(found[3]):
            kind = 'repeated-reads' if found[2].startswith('repeated') else 'large-results'
            reads.append(dict(kind=kind, source=source, line=number, agent=found[1], count=int(found[3])))
    if 'Most read in full:' not in lines:
        return summary, reads
    start = lines.index('Most read in full:') + 1
    for number, line in enumerate(lines[start:start + 5], start + 1):
        match = re.fullmatch(r'\s*(\d+)x .+', line)
        if not match:
            summary['incomplete'] = True
        elif int(match[1]) >= 2:
            reads.append(dict(kind='full-reads', source=source, line=number, count=int(match[1])))
    return summary, reads


def collect(root, previous):
    """Compare only to acknowledged observations. Re-arm a signal after it clears."""
    known = set(previous)
    active, new, missing = [], [], []

    def observe(identity, evidence):
        active.append(identity)
        if identity not in known:
            new.append(evidence)

    documents = {}
    blocks = defaultdict(list)
    for name in POLICIES:
        text = local_text(root, root / name)
        if text is None:
            missing.append(name)
            continue
        documents[name] = text
        for key, line in rule_blocks(text.splitlines()):
            blocks[key].append(dict(source=name, line=line))

    size = None
    if POLICIES[0] in documents:
        size = len(documents[POLICIES[0]].encode())
        if size * 10 >= 9 * AGENTS_MAX_BYTES:
            band = 'over' if size > AGENTS_MAX_BYTES else 'near'
            observe('size:' + band, dict(kind='instruction-size', band=band, bytes=size,
                                         limit=AGENTS_MAX_BYTES, source=POLICIES[0]))
        if POLICIES[1] in documents:
            for item in broad_sections(documents[POLICIES[1]].splitlines(), documents[POLICIES[0]]):
                observe('section:' + item['anchor'] + ':' + ','.join(item['nested']), item)
    for key, locations in blocks.items():
        if len(locations) > 1:
            observe('duplicate:' + key + ':' + str(len(locations)),
                    dict(kind='duplicate-rule', locations=locations))
    usage, reads = weekly_reads(root)
    for item in reads:
        observe(f"reads:{item['source']}:{item['line']}", item)
    return dict(new=new, active=active, missing=missing, instruction_bytes=size,
                limit=AGENTS_MAX_BYTES, weekly=usage)
