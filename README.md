# Evidências de "A rédea é parte do arreio"

Este repositório reúne o material que sustenta a seção IV do artigo "A rédea é parte do arreio: harnesses de agentes e a questão de quem controla a IA judicial", de Pedro Mourão, e permite ao leitor conferir cada remissão das notas 56 a 88 ao código-fonte do ApoIA e ao banco de prompts do Tribunal Regional Federal da 2ª Região.

## O que o artigo afirma e o que este pacote prova

O pacote prova a existência, o conteúdo e a datação dos arquivos citados. Não prova, nem o artigo afirma, que esse código operasse em produção. A análise do artigo trata o código que esteve público enquanto público e formula seus efeitos como hipótese, sob a premissa ficta de que aquele código específico operasse em produção. É avaliação do autor, e não fato apurado, que o repositório público era provavelmente mais um ambiente de testes do que reflexo do sistema em execução. Ainda assim, a autenticidade da origem faz dele a fonte mais valiosa hoje disponível para a reflexão. Nada aqui imputa ao tribunal negligência ou ineficiência.

O artigo distingue o que é observação direta do código ou dos prompts, verificável por este pacote, do que é inferência do autor, marcada no texto com expressões como "do que se infere" e com o condicional.

## Fontes e versões

| Referência no artigo | Repositório | Commit | Data |
|---|---|---|---|
| TRF2, 2026a (código) | pbms01/apoia, fork público de trf2-jus-br/apoia | c50da5ebea3bd03731812d8fbaed5429c3e23977 | 13 ago. 2026 |
| TRF2, 2024 (código) | pbms01/apoia | f3173270e38b836a6a6f0900381918a08a6810ba | 4 dez. 2024 |
| TRF2, 2026c (prompts) | trf2-jus-br/prompts | 0b092dffac50273aa665a924c5ed7dc4a7338ee0 | 2 dez. 2026 |
| TRF2, 2026b (manual) | https://trf2.gitbook.io/apoia | | acesso em 8 dez. 2026 |

O repositório oficial trf2-jus-br/apoia passou a exigir credencial em data não apurada, entre agosto e dezembro de 2026. O fork pbms01/apoia foi criado em 25 jun. 2025, quando o original era público, foi sincronizado pela última vez em 15 ago. 2026 e não tem commits do autor. Como o hash de um commit identifica seu conteúdo e todo o histórico anterior, a presença dos commits citados na cópia basta para reproduzir o estado do repositório oficial naquele momento.

O GitHub registra o fork como derivado de victorfernandesraton/apoia, cópia de terceiro. Essa cópia contém sete commits de 4 a 6 dez. 2024 que não pertencem ao histórico oficial, e por isso não foi usada como fonte. A prova está em `evidencias/historico/`.

## Conteúdo

| Caminho | O que é |
|---|---|
| `indice-notas.md` | Cada remissão das notas 56 a 88 com permalink no commit exato e as linhas citadas |
| `fontes/apoia`, `fontes/prompts` | Submódulos fixados nos commits citados (c50da5e e 0b092df), que apontam para as cópias públicas sem copiar o conteúdo |
| `evidencias/github-api/` | Respostas da API pública do GitHub, capturadas em 9 dez. 2026, sem autenticação, para as fontes e para as demais cópias públicas encontradas; a de trf2-jus-br/apoia devolve 404 |
| `fontes/` | Fontes do artigo lidas no original pelo autor, coletadas segundo `fontes/PROTOCOLO.md`: cópia integral dos atos oficiais e das obras com licença que permite redistribuição, e hash das demais, com origem, data e licença em `fontes/registro.csv` |
| `evidencias/software-heritage.md` | Situação dos arquivamentos, snapshots e SWHID dos commits citados |
| `evidencias/historico/` | Lista dos commits de terceiro ausentes do histórico oficial e o diff de lib/proc/process.ts entre f317327 e 753182a |
| `evidencias/contagem-prompts-0b092df.txt` | Saída de `scripts/contar_prompts.py` (84 prompts: 4 padrão, 15 beta-teste, 46 ocultos, 19 sem marcação), base da nota 58 |
| `scripts/` | Scripts que geram o índice, contam os prompts e refazem todas as verificações |
| `MANIFEST.sha256` | Hash SHA-256 de cada arquivo do pacote |

## Política de licenças e de segredos

Este pacote não copia o código do ApoIA nem os prompts. O histórico do código contém, em arquivos de configuração de implantação, identificadores de chave de acesso da AWS e valores de segredos, alguns cifrados e outros não, inclusive no commit c50da5e. Republicá-los não acrescenta nada à prova, já que a cópia pública e o Software Heritage bastam para reproduzir cada commit pelo hash. Por isso foram retirados os bundles do histórico que uma versão de trabalho do pacote incluía, e o script de verificação passou a ler as cópias públicas. Nenhum arquivo deste pacote contém credencial, o que foi conferido por busca de padrões de chaves (AWS, GitHub, Google, OpenAI, Slack e chaves privadas). O banco de prompts não declara licença e é apenas apontado. Notícias e documentos de terceiros citados no artigo entram apenas como URL e link de arquivo, sem cópia do conteúdo.

## Preservação independente

Os arquivamentos no Software Heritage de pbms01/apoia, trf2-jus-br/prompts e victorfernandesraton/apoia, pedidos em 9 dez. 2026, terminaram com visita completa. Os snapshots, os SWHID de cada commit citado e os arquivamentos posteriores de danilaruiva-droid/apoia, crivano/apoia-manual e pbms01/prompts, também concluídos, estão em `evidencias/software-heritage.md`. O repositório oficial trf2-jus-br/apoia nunca foi arquivado pelo Software Heritage. O fork pbms01/prompts, criado em 9 dez. 2026, é segunda cópia pública do banco de prompts.

## Como verificar

```bash
git clone --recurse-submodules <URL deste repositório>
cd <pasta>
bash scripts/verificar.sh
```

O script confere o manifesto, confirma que c50da5e e f317327 estão na cópia pública e que f317327 é ancestral de c50da5e, lista os commits de terceiro ausentes do histórico oficial e refaz a contagem dos prompts no commit 0b092df.

Para conferir uma nota em particular, abra `indice-notas.md` e siga o permalink. Os números de linha referem-se ao arquivo no commit indicado, e não à versão atual de qualquer repositório.

## Como citar

Cada versão deste pacote tem DOI próprio no Zenodo, indicado na nota metodológica do artigo e nas referências. A versão 1.0.2 corrige a numeração das notas, que passou de 53 a 85 para 56 a 88 depois que o artigo ganhou três notas antes da seção IV, sem mudar o conteúdo de cada remissão. Retira também do inventário cinco obras que o artigo deixou de citar (Di Pietro, Leveson, Matthias, Mello e Parasuraman), porque o pacote guarda apenas as fontes que o artigo usa.
