"""Gera indice-notas.md: cada referência a arquivo e linhas nas notas 53-85
vira permalink com hash completo. A base (2026a, 2024, 2026c) é a última
citada antes do caminho, que é como as notas ABNT encadeiam as remissões."""
import json, re, subprocess, sys
notas = json.load(open(sys.argv[1]))
APOIA, PROMPTS = sys.argv[2], sys.argv[3]
BASES = {
 '2026a': ('https://github.com/pbms01/apoia/blob/c50da5ebea3bd03731812d8fbaed5429c3e23977', APOIA, 'c50da5ebea3bd03731812d8fbaed5429c3e23977'),
 '2024':  ('https://github.com/pbms01/apoia/blob/f3173270e38b836a6a6f0900381918a08a6810ba', APOIA, 'f3173270e38b836a6a6f0900381918a08a6810ba'),
 '2026c': ('https://github.com/trf2-jus-br/prompts/blob/0b092dffac50273aa665a924c5ed7dc4a7338ee0', PROMPTS, '0b092dffac50273aa665a924c5ed7dc4a7338ee0'),
}
COMMITS = {'71f8186': 'trf2-jus-br/prompts', 'acc63d2': 'trf2-jus-br/prompts', '7123405': 'trf2-jus-br/prompts'}
PATH = r'((?:[\w.\-*]+/|\(main\)/)*[\w.\-*]+\.(?:tsx|ts|md))'
tok = re.compile(r'REGIÃO, (2026a|2026b|2026c|2024)|' + PATH + r'(?:, (l\. [\d\-, e]+(?:\([^)]*\)[\d\-, e]*)*))?|commits? ([0-9a-f]{7})(?: e ([0-9a-f]{7}))?')
def existe(repo, sha, path):
    return subprocess.run(['git', '-C', repo, 'cat-file', '-e', f'{sha}:{path}'], capture_output=True).returncode == 0
def full(repo, short):
    return subprocess.run(['git', '-C', repo, 'rev-parse', short], capture_output=True, text=True).stdout.strip()
out = ['# Índice das notas 53 a 85', '',
 'Cada linha liga a remissão da nota ao arquivo, no commit exato, com as linhas citadas. '
 'A coluna Conferido indica se o arquivo existe naquele commit nos clones usados pelo autor (gerado por scripts/gerar_indice.py). '
 'Remissões a prompts (2026c) apontam para trf2-jus-br/prompts, que não tem licença declarada e por isso não é redistribuído aqui.', '',
 '| Nota | Base | Arquivo | Linhas | Permalink | Conferido |', '|---|---|---|---|---|---|']
for n in sorted(notas, key=int):
    base = None
    for m in tok.finditer(notas[n]):
        if m.group(1): base = m.group(1); continue
        if m.group(4) and n in ('72', '74', '85'):
            for c in filter(None, [m.group(4), m.group(5)]):
                h = full(PROMPTS, c)
                out.append(f'| {n} | commit | {c} | | https://github.com/trf2-jus-br/prompts/commit/{h} | {"sim" if h else "não"} |')
            continue
        if m.group(4): continue
        path = m.group(2)
        linhas = re.sub(r',?\s*e?$', '', (m.group(3) or '').strip()).strip()
        # Nas notas 80 e 81 a base (2026c) vem depois dos nomes de prompts.
        if base == '2026a' and path.endswith('.md') and not path.startswith('prompts/'):
            base_local = '2026c'
        else:
            base_local = base
        if '*' in path:
            pat = path.replace('*', '')
            achados = subprocess.run(['git', '-C', PROMPTS, 'ls-tree', '-r', '--name-only', BASES['2026c'][2]], capture_output=True, text=True).stdout.split()
            pre, suf = path.split('*')
            achados = [a for a in achados if a.startswith(pre) and a.endswith(suf)]
            out.append(f'| {n} | 2026c | {path} | | ' + '<br>'.join(f'{BASES["2026c"][0]}/{a}' for a in achados) + f' | {len(achados)} arquivos |'); continue
        base_salva, base = base, base_local
        if base not in BASES:
            out.append(f'| {n} | {base or "?"} | {path} | {linhas} | (base sem código) | |'); base = base_salva; continue
        url, repo, sha = BASES[base]
        nums = re.findall(r'\d+(?:-\d+)?', re.sub(r'\([^)]*\)', '', linhas))
        anc = ''
        if nums:
            a = nums[0].split('-'); anc = f'#L{a[0]}' + (f'-L{a[1]}' if len(a) > 1 else '')
        ok = existe(repo, sha, path)
        out.append(f'| {n} | {base} | {path} | {linhas[3:] if linhas else ""} | {url}/{path}{anc} | {"sim" if ok else "NÃO"} |')
        base = base_salva
open(sys.argv[4], 'w').write('\n'.join(out) + '\n\nO permalink abre na primeira faixa de linhas; as demais faixas estão na coluna Linhas.\n')
