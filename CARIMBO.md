# Carimbos OpenTimestamps do manifesto

Os carimbos ficam fora do manifesto, assim como este arquivo, para evitar circularidade. Cada um cobre uma versão do MANIFEST.sha256.

| Carimbo | Manifesto coberto | SHA-256 do manifesto | Feito em |
|---|---|---|---|
| `MANIFEST.sha256.ots` | MANIFEST.sha256 atual, que inclui a 3ª leva de fontes (5b8054c) e o registro atualizado em 9 dez. 2026 | d9cff14c611b0fb5d580218bd062275e04efa07c5292b913a1f782e3014d2dbe | 9 dez. 2026, 14:45 UTC |
| `MANIFEST.sha256.982b11b.ots` | MANIFEST.sha256 do commit 982b11b | 8a11b0971a39d62ded9c7b73329a04bfa86c6b50df9819fe9aaece403304ad0f | 9 dez. 2026, 14:16 UTC |

Para verificar o carimbo atual, rode `ots verify MANIFEST.sha256.ots`. Para o anterior, extraia o manifesto daquele commit e indique o arquivo: `git show 982b11b:MANIFEST.sha256 > MANIFEST-982b11b.sha256` e `ots verify -f MANIFEST-982b11b.sha256 MANIFEST.sha256.982b11b.ots`. Enquanto a prova não estiver completa, `ots upgrade <arquivo>.ots` a incorpora depois da confirmação no Bitcoin.

Os dois carimbos foram completados com ots upgrade em 9 dez. 2026, às 20:32 UTC. Ambos estão ancorados no Bitcoin, no bloco 979441 (minerado em 9 dez. 2026, 15:59:33 UTC), e também nos blocos 979445 e 979452, um por calendário. A raiz de Merkle de cada um desses blocos foi conferida contra o explorador blockstream.info. O ots verify exige um nó Bitcoin local ou a verificação em opentimestamps.org.

O arquivo `.zenodo.json`, com os metadados do depósito no Zenodo, foi acrescentado depois dos carimbos e também fica fora do manifesto.
