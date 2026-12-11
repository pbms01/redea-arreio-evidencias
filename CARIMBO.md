# Carimbos OpenTimestamps do manifesto

Os carimbos ficam fora do manifesto, assim como este arquivo, para evitar circularidade. Cada um cobre uma versão do MANIFEST.sha256.

| Carimbo | Manifesto coberto | SHA-256 do manifesto | Feito em |
|---|---|---|---|
| `MANIFEST.sha256.ots` | MANIFEST.sha256 atual (v1.0.2: notas renumeradas para 56 a 88, obras que o artigo não cita retiradas do inventário e `.zenodo.json` incluído no manifesto) | 83bd8a829508dab6b94b1afbb5c9dcb9b8c6665d2f90970f1f1f3988cd2ae362 | 11 dez. 2026, 13:01 UTC |
| `MANIFEST.sha256.5efd504.ots` | MANIFEST.sha256 dos commits 5efd504 a 348e1c2 (v1.0 e v1.0.1), com a 3ª leva de fontes (5b8054c) | d9cff14c611b0fb5d580218bd062275e04efa07c5292b913a1f782e3014d2dbe | 9 dez. 2026, 14:45 UTC |
| `MANIFEST.sha256.982b11b.ots` | MANIFEST.sha256 do commit 982b11b | 8a11b0971a39d62ded9c7b73329a04bfa86c6b50df9819fe9aaece403304ad0f | 9 dez. 2026, 14:16 UTC |

Para verificar o carimbo atual, rode `ots verify MANIFEST.sha256.ots`. Para um anterior, extraia o manifesto do commit correspondente e indique o arquivo. Por exemplo: `git show 5efd504:MANIFEST.sha256 > MANIFEST-5efd504.sha256` e `ots verify -f MANIFEST-5efd504.sha256 MANIFEST.sha256.5efd504.ots`; ou `git show 982b11b:MANIFEST.sha256 > MANIFEST-982b11b.sha256` e `ots verify -f MANIFEST-982b11b.sha256 MANIFEST.sha256.982b11b.ots`. Enquanto a prova não estiver completa, `ots upgrade <arquivo>.ots` a incorpora depois da confirmação no Bitcoin.

Os carimbos `MANIFEST.sha256.5efd504.ots` (até 11 dez. 2026 chamado `MANIFEST.sha256.ots`) e `MANIFEST.sha256.982b11b.ots` foram completados com ots upgrade em 9 dez. 2026, às 20:32 UTC. Ambos estão ancorados no Bitcoin, no bloco 979441 (minerado em 9 dez. 2026, 15:59:33 UTC), e também nos blocos 979445 e 979452, um por calendário. A raiz de Merkle de cada um desses blocos foi conferida contra o explorador blockstream.info. O ots verify exige um nó Bitcoin local ou a verificação em opentimestamps.org.

O carimbo atual foi submetido em 11 dez. 2026 a quatro calendários (a.pool.opentimestamps.org, b.pool.opentimestamps.org, a.pool.eternitywall.com e ots.btc.catallaxy.com). Ainda está pendente de confirmação no Bitcoin; depois dela, rode `ots upgrade MANIFEST.sha256.ots`.

Desde a v1.0.2, o arquivo `.zenodo.json`, com os metadados do depósito no Zenodo, faz parte do manifesto.
