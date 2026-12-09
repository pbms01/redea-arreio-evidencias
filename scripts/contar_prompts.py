#!/usr/bin/env python3
"""Conta os prompts do banco trf2-jus-br/prompts e suas marcações de compartilhamento.

Uso: python3 contar_prompts.py <caminho do clone no commit 0b092df>

Decisão: conta como prompt todo arquivo .md com front matter YAML (bloco
iniciado por '---' na primeira linha), excluídos README.md e AGENTS.md, e lê
o campo 'share'. Ausência do campo é reportada como 'sem marcação'.
"""
import sys, pathlib, collections
root = pathlib.Path(sys.argv[1])
c = collections.Counter(); total = 0
for p in sorted(root.rglob('*.md')):
    if p.name in ('README.md', 'AGENTS.md') or '.git' in p.parts:
        continue
    lines = p.read_text(encoding='utf-8').splitlines()
    if not lines or lines[0].strip() != '---':
        continue
    total += 1
    share = 'sem marcação'
    for l in lines[1:]:
        if l.strip() == '---':
            break
        if l.startswith('share:'):
            share = l.split(':', 1)[1].strip()
    c[share] += 1
print('total', total)
for k, v in sorted(c.items()):
    print(k, v)
