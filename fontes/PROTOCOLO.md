# Protocolo de coleta das fontes

Cada referência do artigo listada em `inventario.md` é coletada segundo sua categoria. A regra separa o que pode ser republicado do que só pode ser provado.

| Categoria | O que entra neste repositório |
|---|---|
| A. Atos oficiais, decisões e documentos públicos oficiais | Cópia integral do arquivo obtido na fonte oficial (Lei 9.610/1998, art. 8º, IV, exclui esses textos da proteção autoral) |
| B. Preprints e depósitos abertos | Link permanente e hash; cópia integral só quando a licença declarada for Creative Commons ou equivalente que permita redistribuição |
| C. Código | Hash do commit e SWHID, sem redistribuição, porque o histórico contém segredos de configuração |
| D. Obras protegidas | Referência, DOI e hash da cópia consultada, sem a cópia; quando a obra for de acesso aberto com licença que permita redistribuição, cópia integral |
| E. Páginas web | Link de captura no Internet Archive (web.archive.org) e hash da página obtida, sem a cópia |

Para cada item coletado, `fontes/registro.csv` guarda o identificador, a categoria, a URL de origem, a URL final depois de redirecionamentos, o status HTTP, a data e hora UTC da obtenção, o tamanho, o SHA-256, a licença verificada, o link de captura no Internet Archive e se a cópia foi incluída. O hash dos itens não incluídos prova o conteúdo consultado sem republicá-lo; o autor guarda essas cópias fora do repositório.

Itens que não puderam ser obtidos ficam no registro com o motivo, sem cópia improvisada de fonte secundária.
