#!/usr/bin/env bash
# Reproduz as verificações do pacote. Uso: bash scripts/verificar.sh
# Requer git, python3 e acesso aos repositórios públicos citados. Se algum deixar
# de existir, use o arquivo do Software Heritage (evidencias/software-heritage.md).
set -euo pipefail
cd "$(dirname "$0")/.."

echo "1. Integridade dos arquivos do pacote"
sha256sum -c MANIFEST.sha256 --quiet && echo "   ok"

echo "2. Commits citados presentes na cópia pública e relação de ancestralidade"
tmp=$(mktemp -d)
# O pacote não redistribui o código: o histórico do ApoIA contém identificadores de
# chave AWS e segredos de configuração, e republicá-los não é necessário para a prova.
git clone -q --bare https://github.com/pbms01/apoia.git "$tmp/apoia"
for c in c50da5ebea3bd03731812d8fbaed5429c3e23977 f3173270e38b836a6a6f0900381918a08a6810ba; do
  git -C "$tmp/apoia" cat-file -e "$c^{commit}" && echo "   $c presente"
done
git -C "$tmp/apoia" merge-base --is-ancestor f3173270e38b836a6a6f0900381918a08a6810ba c50da5ebea3bd03731812d8fbaed5429c3e23977 \
  && echo "   f317327 é ancestral de c50da5e"

echo "3. Commits de terceiro ausentes do histórico oficial"
git clone -q --bare https://github.com/victorfernandesraton/apoia.git "$tmp/vfr"
for c in $(git -C "$tmp/vfr" rev-list f3173270e38b836a6a6f0900381918a08a6810ba..753182a30a7c01204b4ed87673a6211d5b785d06); do
  if git -C "$tmp/apoia" cat-file -e "$c^{commit}" 2>/dev/null; then echo "   $c PRESENTE (diverge do registro)"; else echo "   $c ausente da cópia pbms01"; fi
done

echo "4. Contagem dos prompts no commit 0b092df (requer acesso público a trf2-jus-br/prompts)"
if git clone -q https://github.com/trf2-jus-br/prompts.git "$tmp/prompts" 2>/dev/null; then
  git -C "$tmp/prompts" checkout -q 0b092dffac50273aa665a924c5ed7dc4a7338ee0
  python3 scripts/contar_prompts.py "$tmp/prompts" | diff - evidencias/contagem-prompts-0b092df.txt && echo "   contagem confere"
else
  echo "   repositório indisponível; use o arquivo do Software Heritage indicado no README"
fi
rm -rf "$tmp"
