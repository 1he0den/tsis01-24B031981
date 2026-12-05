"""Import six real, user-facing Codex exchanges from a local session JSONL.

Usage: python scripts/import_ai_transcript.py PATH_TO_SESSION_JSONL
The source log is read only and is not copied into the public repository.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SESSION = Path(sys.argv[1])
entries = [json.loads(line) for line in SESSION.open(encoding='utf-8')]
messages = [entry['payload'] for entry in entries
            if entry.get('type') == 'response_item'
            and entry['payload'].get('type') == 'message']
users = [message for message in messages
         if message.get('role') == 'user'
         and message.get('internal_chat_message_metadata_passthrough', {}).get('turn_id')]
assistants: dict[str, list[dict]] = {}
for message in messages:
    if message.get('role') != 'assistant' or message.get('phase') not in ('commentary', 'final_answer'):
        continue
    turn_id = message.get('internal_chat_message_metadata_passthrough', {}).get('turn_id')
    assistants.setdefault(turn_id, []).append(message)

# User-message positions in this exact project conversation. The prompt prefix
# guards against silently importing another turn if the log format changes.
selection = [
    (1, 'в папке tsis01', 'planning'),
    (8, 'все давай делай', 'implementation'),
    (24, 'по идее по рекуайрментам', 'testing'),
    (18, 'Слушай, мне нужно', 'debugging'),
    (25, 'можно ли как то еще', 'refactoring'),
    (26, 'еще раз пройдись', 'review'),
]

def content_text(message: dict) -> str:
    return ''.join(part.get('text', '') for part in message.get('content', [])
                   if part.get('type') in ('input_text', 'output_text'))

for number, (position, prefix, stage) in enumerate(selection, 1):
    user = users[position]
    prompt = content_text(user)
    if not prompt.startswith(prefix):
        raise ValueError(f'Exchange {number}: unexpected prompt at position {position}')
    turn_id = user['internal_chat_message_metadata_passthrough']['turn_id']
    replies = assistants.get(turn_id, [])
    if not replies or replies[-1].get('phase') != 'final_answer':
        raise ValueError(f'Exchange {number}: complete final response not found')
    combined = prompt + '\n'.join(content_text(reply) for reply in replies)
    if any(secret in combined for secret in ('Alvin Market', '+7 (706)', 'GPA: 3.2')):
        raise ValueError(f'Exchange {number}: excluded personal detail found')
    when = datetime.fromtimestamp(
        user['internal_chat_message_metadata_passthrough']['create_time'],
        timezone(timedelta(hours=5))).date().isoformat()
    path = ROOT / 'ai' / f'exchange-{number:02}.md'
    source = path.read_text(encoding='utf-8')
    source = re.sub(r'(?m)^date:.*$', f'date: {when}', source, count=1)
    source = re.sub(r'(?m)^tool:.*$', 'tool: OpenAI Codex (local session transcript)', source, count=1)
    source = re.sub(r'(?m)^model:.*$', 'model: GPT-6 family (exact variant not exposed in session log)', source, count=1)
    source = re.sub(r'(?m)^stage:.*$', f'stage: {stage}', source, count=1)
    response = '\n\n'.join(
        f'### Assistant {reply["phase"]} message {index}\n\n````text\n{content_text(reply).rstrip()}\n````'
        for index, reply in enumerate(replies, 1))
    replacement = (f'## Exact prompt\n\n````text\n{prompt.rstrip()}\n````\n\n'
                   f'## Complete response\n\n{response}\n\n')
    source = re.sub(r'(?s)## Exact prompt\n.*?(?=## Output used)',
                    lambda _: replacement, source, count=1)
    path.write_text(source, encoding='utf-8')
    print(f'{path.name}: {len(replies)} assistant messages including final answer')

# Preserve the exact first implementation prompt and its first usable final
# response separately, as required by the submission guide.
first = users[8]
first_replies = assistants[first['internal_chat_message_metadata_passthrough']['turn_id']]
evidence = ROOT / 'docs/evidence'
(evidence / 'initial-prompt.md').write_text(
    '# Initial implementation prompt\n\n'
    'The earlier planning prompt is preserved in `ai/exchange-01.md`. The exact '
    'prompt authorizing implementation was:\n\n````text\n'
    + content_text(first).rstrip() + '\n````\n', encoding='utf-8')
(evidence / 'first-usable-output.md').write_text(
    '# First usable AI output\n\n'
    'This is the exact final user-facing response for the initial implementation '
    'turn from the local Codex session log. It describes the first usable local '
    'version; the exact source snapshot from that moment was not separately saved.\n\n'
    '````text\n' + content_text(first_replies[-1]).rstrip() + '\n````\n',
    encoding='utf-8')
