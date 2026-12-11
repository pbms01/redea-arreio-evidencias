# Carimbos OpenTimestamps do manifesto

Os carimbos ficam fora do manifesto, assim como este arquivo, para evitar circularidade. Cada um cobre uma versão do MANIFEST.sha256.

| Carimbo | Manifesto coberto | SHA-256 do manifesto | Feito em |
|---|---|---|---|
| `MANIFEST.sha256.ots` | MANIFEST.sha256 atual (v1.0.2: notas renumeradas para 56 a 88, obras que o artigo não cita retiradas do inventário e `.zenodo.json` incluído no manifesto) | 83bd8a829508dab6b94b1afbb5c9dcb9b8c6665d2f90970f1f1f3988cd2ae362 | 11 dez. 2026, 13:01 UTC |
| `MANIFEST.sha256.5efd504.ots` | MANIFEST.sha256 dos commits 5efd504 a 348e1c2 (v1.0 e v1.0.1), com a 3ª leva de fontes (5b8054c) | d9cff14c611b0fb5d580218bd062275e04efa07c5292b913a1f782e3014d2dbe | 9 dez. 2026, 14:45 UTC |
| `MANIFEST.sha256.982b11b.ots` | MANIFEST.sha256 do commit 982b11b | 8a11b0971a39d62ded9c7b73329a04bfa86c6b50df9819fe9aaece403304ad0f | 9 dez. 2026, 14:16 UTC |

Para verificar o carimbo atual, rode `ots verify MANIFEST.sha256.ots`. Para um anterior, extraia o manifesto do commit correspondente e indique o arquivo. Por exemplo: `git show 5efd504:MANIFEST.sha256 > MANIFEST-5efd504.sha256` e `ots verify -f MANIFEST-5efd504.sha256 MANIFEST.sha256.5efd504.ots`; ou `git show 982b11b:MANIFEST.sha256 > MANIFEST-982b11b.sha256` e `ots verify -f MANIFEST-982b11b.sha256 MANIFEST.sha256.982b11b.ots`. Enquanto a prova não estiver completa, `ots upgrade <arquivo>.ots` a incorpora depois da confirmação no Bitcoin.

Os carimbos `MANIFEST.sha256.5efd504.ots` (até 11 dez. 2026 chamado `MANIFEST.sha256.ots`) e `MANIFEST.sha256.982b11b.ots` foram completados com ots upgrade em 9 dez. 2026, às 20:32 UTC. Ambos estão ancorados no Bitcoin, no bloco 979441 (minerado em 9 dez. 2026, 15:59:33 UTC), e também nos blocos 979445 e 979452, um por calendário. A raiz de Merkle de cada um desses blocos foi conferida contra o explorador blockstream.info. O ots verify exige um nó Bitcoin local ou a verificação em opentimestamps.org.

O carimbo atual foi submetido em 11 dez. 2026, às 13:01 UTC, a quatro calendários (a.pool.opentimestamps.org, b.pool.opentimestamps.org, a.pool.eternitywall.com e ots.btc.catallaxy.com) e completado com ots upgrade no mesmo dia, às 16:43 UTC. Está ancorado no Bitcoin no bloco 979697 (minerado em 11 dez. 2026, 16:12:57 UTC; hash do bloco 00000000000000000001b5ff23a070f8af5e167bb90898a0c8a3c93fb3e81b4f), pela atestação do calendário alice.btc.calendar.opentimestamps.org. A raiz de Merkle calculada pela prova, b7b05cf9945c92b8b8444e8aad0733e40a5df7b72a078668f41b04c74df43cb6, foi conferida contra a do bloco 979697 no explorador blockstream.info. Os demais calendários ainda constavam como pendentes; um novo `ots upgrade` pode acrescentar as atestações deles, sem alterar a validade da prova.

Desde a v1.0.2, o arquivo `.zenodo.json`, com os metadados do depósito no Zenodo, faz parte do manifesto.
