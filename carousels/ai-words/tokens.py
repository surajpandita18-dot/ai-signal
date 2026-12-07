# Reproduces the token counts on slide 2 (and the save sheet) with OpenAI's own tokenizer library.
# Run:  uv run -q --with tiktoken==0.14.0 python ai-words/tokens.py
# cl100k_base = GPT-4 / GPT-3.5 tokenizer (2023); o200k_base = GPT-4o tokenizer (May 2024).
import tiktoken

Q = {
    'English': 'Will it rain in Delhi tomorrow?',
    'Hinglish': 'Kya kal Delhi mein baarish hogi?',
    'Hindi': 'क्या कल दिल्ली में बारिश होगी?',
}
print('tiktoken', tiktoken.__version__, '| gpt-4o ->', tiktoken.encoding_for_model('gpt-4o').name)
for enc in ('cl100k_base', 'o200k_base'):
    e = tiktoken.get_encoding(enc)
    print('==', enc)
    for k, s in Q.items():
        ids = e.encode(s)
        print(f'{k:9} {len(ids):3}', [e.decode_single_token_bytes(i).decode('utf-8', 'replace') for i in ids])
