from opencode_ai import Opencode

client = Opencode(base_url='http://localhost:8020')

session = client.session.create(title='SDK Test')
print(f'1. Session created: {session.id}')
print(f'   Directory: {session.directory}')

print()
print('2. Sending message...')
result = client.session.execution.prompt(
    session.id,
    model={'provider_id': 'Litellm', 'model_id': 'MiniMax-M2.5'},
    parts=[{'type': 'text', 'text': 'Write a short story about a robot, at least 500 words'}],
)

print(f'   Type: {type(result).__name__}')
print(f'   Info: {result.info}')
print(f'   Parts count: {len(result.parts)}')

all_text = []
for p in result.parts:
    if isinstance(p, dict):
        if p.get('type') == 'text' and p.get('text', '').strip():
            all_text.append(p['text'])

full_text = '\n'.join(all_text)
print(f'   Text length: {len(full_text)} chars')
print()
print('   ' + full_text)

print()
print('3. Getting messages...')
messages = client.session.messages.list(session.id)
print(f'   Total messages: {len(messages)}')
for msg in messages:
    info = msg.info if isinstance(msg.info, dict) else vars(msg.info) if hasattr(msg.info, '__dict__') else {'role': 'unknown'}
    role = info.get('role', 'unknown')
    for p in msg.parts:
        if isinstance(p, dict) and p.get('text', '').strip():
            print(f'   [{role}] {p["text"][:100]}...')
