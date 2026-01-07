# Safe runner for non-heavy notebook parts
import warnings
warnings.filterwarnings("ignore")

import importlib
import os

print("Running safe parts of LangchainRAG.ipynb")

# Check dataset
dataset_path = 'dataset.txt'
if not os.path.exists(dataset_path):
    print(f"Missing {dataset_path} — cannot run parsing steps.")
    raise SystemExit(1)

with open(dataset_path, 'r', encoding='utf-8') as f:
    data = f.read()

# Basic cleanup and parsing (as in the notebook)
data = data.replace('\n\n', '\n')
parts = data.split('---')
for i in range(0, len(parts)):
    if i == 4:
        parts[i] = parts[i].replace('\n**', '\n###').replace('**', '')
    elif i == 3:
        parts[i] = parts[i].replace('**', '')
    else:
        parts[i] = parts[i].replace('**', '')

ques_ans = dict()
for i in range(0, len(parts)):
    temp = parts[i]
    temp = temp.split('\n###')
    for j in range(1, len(temp)):
        tp = temp[j].split('\n')
        if len(tp) >= 1:
            key = tp[0]
            val = " ".join(tp[1:]) if len(tp) > 1 else ""
            ques_ans[key] = val

content = ''
for key, value in ques_ans.items():
    tmp = key + ' ' + value
    content += tmp + '\n'

print(f"Parsed {len(ques_ans)} Q/A items. Content length: {len(content)} chars")
print('--- Sample content (first 800 chars) ---')
print(content[:800])
print('--- end sample ---')

# Check availability of core packages used later in the notebook
required = ['langchain', 'sentence_transformers', 'fasttext', 'huggingface_hub', 'transformers', 'evaluate', 'datasets', 'faiss', 'sklearn']
status = {}
for pkg in required:
    try:
        __import__(pkg)
        status[pkg] = 'OK'
    except Exception:
        status[pkg] = 'MISSING'

print('\nDependency check:')
for k, v in status.items():
    print(f" - {k}: {v}")

print('\nSafe run complete. To execute remaining cells you need the missing packages installed and sufficient resources (RAM/VRAM).')
