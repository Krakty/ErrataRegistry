# SPDX-License-Identifier: MIT
"""Compare published integration commits. Never check out or execute fork code."""
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote

BRANCHES = {'Errata': 'renkuos/integration', 'ErrataPorts': 'ports/integration'}
REPORTS = Path('reports')


def api(repo, path):
    return json.loads(subprocess.check_output(
        ['gh', 'api', f'repos/Krakty/{repo}/{path}'], text=True))


def subject(text, limit=150):
    line = text.splitlines()[0][:limit] if text else 'Untitled change'
    # A code span keeps published subjects from rendering as links or mentions.
    return line.replace('`', "'").replace('|', '¦')


def section(repo, old, new):
    base = f'https://github.com/Krakty/{repo}'
    diff = api(repo, f'compare/{old}...{new}')
    if diff['status'] != 'ahead' or diff['commits'][-1]['sha'] != new:
        raise ValueError(f'{repo} history changed. Review the baseline first.')
    changes = [c for c in diff['commits'] if len(c['parents']) < 2]
    count = diff['total_commits']
    label = '1 commit' if count == 1 else f'all {count} commits'
    lines = [f'## {repo}', '',
             f"[Compare {label}]({base}/compare/{old}...{new})",
             '']
    if changes:
        lines += ['Latest individual changes, up to 25. Each link opens the full patch and commit notes.', '']
    for item in reversed(changes[-25:]):
        sha = item['sha']
        message = item['commit']['message']
        evidence = re.search(r'(?im)^(?:how (?:this|it) was tested|tests?|testing|reproduction|validation)\b', message)
        label = ' · [test or reproduction notes]' if evidence else ''
        link = f'{base}/commit/{sha}'
        if label:
            label += f'({link})'
        lines.append(f'- [`{sha[:10]}`]({link}) `{subject(message)}`{label}')
        if evidence:
            paragraph = message[evidence.start():].split('\n\n', 1)[0]
            paragraph = re.split(r'(?im)^(?:signed-off-by|co-authored-by|assisted-by|claude-session):', paragraph)[0]
            excerpt = ' '.join(paragraph.split())
            if len(excerpt) > 420:
                excerpt = excerpt[:420].rsplit(' ', 1)[0] + '…'
            if len(excerpt) > 24 and not re.search(
                    r'(?i)(?:@|://|/home/|/mnt/|\.lan\b|password|token|secret|private key|\b(?:\d+\.){3}\d+\b)', excerpt):
                lines.append(f'  - Recorded in the commit · `{subject(excerpt, 421)}`')
    tests = [f for f in diff.get('files', []) if re.search(
        r'(^|/)(?:tests?|[^/]*test[^/]*\.[a-z]+)(/|$)', f['filename'], re.I)]
    if tests:
        lines += ['', '### Changed test files', '']
        for f in tests[:12]:
            name = f['filename']
            rev = old if f['status'] == 'removed' else new
            lines.append(f"- [{f['status']}]({base}/blob/{rev}/{quote(name)}) `{subject(name)}`")
    return '\n'.join(lines)


def main():
    state = REPORTS / 'heads.json'
    old = json.loads(state.read_text())
    heads = {repo: api(repo, 'branches/' + quote(branch, safe=''))['commit']['sha']
             for repo, branch in BRANCHES.items()}
    if heads == old:
        print('No integration changes. No report published.')
        return
    sections = [section(r, old[r], tip) for r, tip in heads.items() if old[r] != tip]
    day = datetime.now(timezone.utc).date().isoformat()
    file = REPORTS / f'{day}.md'
    with file.open('x') as out:
        out.write('<!-- SPDX-License-Identifier: MIT -->\n')
        out.write(f'# Errata development report · {day} UTC\n\n')
        out.write('Changes since the previous report. Test links identify commit notes '
                  'and files for review. This report does not run tests or close tickets.\n\n')
        out.write('\n\n'.join(sections) + '\n')
    state.write_text(json.dumps(heads, indent=2) + '\n')


if __name__ == '__main__':
    main()
