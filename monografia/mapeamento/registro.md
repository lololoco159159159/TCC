# Registro do mapeamento sistemático da literatura

Registro de cada etapa do mapeamento do capítulo 2 da monografia: o protocolo, as buscas piloto, a execução
final, a triagem e a busca complementar. Os números relatados no texto vêm deste registro e dos arquivos
`resultados.csv` e `triagem.csv`.

## 1. Protocolo (fixado em 03/12/2026, antes da execução final)

**Objetivo:** identificar e caracterizar softwares — sites, plataformas web, sistemas web e aplicativos — que
apoiam o professor no trabalho com o currículo, em especial com a BNCC, e as tecnologias usadas no
desenvolvimento deles.

**Questões de pesquisa:**
- **QP1.** Que softwares apoiam o professor na consulta, na organização ou na visualização do currículo, ou no
  planejamento de aulas a partir dele?
- **QP2.** Que funcionalidades esses softwares oferecem ao professor?
- **QP3.** Como a BNCC ou o currículo é representado nesses softwares (listas, filtros, menus, grafos)?
- **QP4.** Que tecnologias são usadas no desenvolvimento desses softwares, em especial na interface?
- **QP5.** Que recursos de acessibilidade esses softwares oferecem?

**Critérios de inclusão:**
- **CI1.** O estudo apresenta um software (site, plataforma web, sistema web ou aplicativo) desenvolvido ou
  analisado pelos autores.
- **CI2.** O software apoia o professor na consulta, na organização ou na visualização de currículos ou de
  conteúdos educacionais, ou no planejamento de aulas a partir deles.
- **CI3.** O estudo descreve as funcionalidades ou as tecnologias do software.

**Critérios de exclusão:**
- **CE1.** Estudo duplicado ou sem texto completo disponível.
- **CE2.** Publicação incompleta ou curta: resumo, pôster, tutorial, palestra ou artigo com menos de cinco
  páginas.
- **CE3.** Publicação anterior a 2018.
- **CE4.** Texto em língua que não é o português nem o inglês.
- **CE5.** Software voltado apenas ao estudante, sem papel para o professor.

**PICOC:**

| Elemento | Definição |
|---|---|
| População | Professores |
| Intervenção | Softwares: sites, plataformas web, sistemas web e aplicativos |
| Comparação | Não se aplica |
| Resultado | Apoio à consulta, à organização e à visualização do currículo e ao planejamento de aulas |
| Contexto | Educação no Brasil, em bases nacionais |

**Período e línguas:** de 2018 (a versão final da BNCC) a 2026; português e inglês.

**Fontes:**
- **SOL (SBC OpenLib):** todos os anais de eventos publicados na biblioteca da SBC. A busca geral do portal
  exige login, então a string é executada na busca pública de cada evento, um a um, a partir da lista do sitemap
  do portal.
- **RENOTE:** Revista Novas Tecnologias na Educação, na busca pública da revista.

**Busca complementar:** os mesmos termos em um buscador da web, para a literatura que não está nas duas
bases, como trabalhos de conclusão de curso em repositórios institucionais.

**Estudos de controle:** trabalhos já conhecidos que a string deve recuperar, para calibrá-la nas buscas piloto
(Seção 2):
- Monteiro, Falcão e Rodrigues (2024), EduComp — a HackEduComp e o seu repositório de planos de aula;
- Silva et al. (2025), EnCompIF — a ferramenta de autoria de currículo baseada em grafos de conhecimento;
- Laranjeira e Bezerra (2025), WEI — o gerador de planos de aula alinhados à BNCC;
- Almeida et al. (2024), SBIE — o TrilhEdu, com trilhas de aprendizagem desenhadas como grafos.

**String inicial:**

```
("BNCC" OR "Base Nacional Comum Curricular" OR currículo OR curriculum OR "planos de aula"
 OR "lesson plans" OR "conteúdo educacional" OR "educational content")
AND
("plataforma web" OR "sistema web" OR "aplicação web" OR site OR aplicativo
 OR "web platform" OR "web system" OR "web application")
```

## 2. Buscas piloto e calibração (03/12/2026)

A calibração segue Kitchenham e Charters (2007, p. 14, Seção 6.1.1): a estratégia de busca é iterativa e se
beneficia de buscas de teste e de "checking trial research strings against lists of already known primary
studies". As buscas piloto foram feitas nos quatro eventos dos estudos de controle (EduComp, EnCompIF, WEI e
SBIE), com o período de 2018 a 2026.

**O que as buscas piloto mostraram sobre a busca do SOL:**
- **Só metadados:** a busca considera título, resumo e palavras-chave, e não o texto completo. "React", que
  aparece só no texto completo de Laranjeira e Bezerra (2025), não devolve esse artigo no WEI.
- **Acentos:** "curriculo", sem acento, não devolve nada no EnCompIF; "currículo" devolve.
- **Plural:** não há junção de singular e plural. "system" devolve o TrilhEdu no SBIE, e "systems" não. A string
  traz as duas formas dos termos principais.
- **Operadores:** a busca aceita `AND`, `OR`, frases entre aspas e parênteses.

**Piloto 1 — a string inicial (Seção 1):** devolveu 4 resultados (WEI 1, SBIE 3) e só 2 dos 4 estudos de
controle.
- Laranjeira e Bezerra (2025) e Almeida et al. (2024) voltaram.
- Monteiro, Falcão e Rodrigues (2024) não voltaram: o resumo não fala em plataforma, site ou aplicativo, mas em
  "materiais de apoio" aos professores.
- Silva et al. (2025) não voltaram: o resumo fala em "ferramenta de autoria", sem "web".

**Piloto 2 — a string calibrada:**
- **O que mudou:** o segundo bloco passou a nomear o artefato de forma geral (plataforma, sistema,
  ferramenta, aplicativo, site, repositório, materiais de apoio, software), sem exigir "web". Os dois blocos
  ganharam as formas no singular e no plural e os termos em inglês.
- **Resultado:** 126 resultados (EduComp 21, EnCompIF 3, WEI 30, SBIE 72) e **os 4 estudos de controle**.
- **Decisão:** é a string final.

**String final:**

```
("BNCC" OR "Base Nacional Comum Curricular" OR currículo OR currículos OR curricular OR curriculum
 OR "plano de aula" OR "planos de aula" OR "planejamento de aulas" OR "lesson plan" OR "lesson plans"
 OR "conteúdo educacional" OR "conteúdos educacionais" OR "educational content")
AND
(plataforma OR plataformas OR sistema OR sistemas OR ferramenta OR ferramentas OR aplicativo OR aplicativos
 OR site OR sites OR repositório OR repositórios OR "materiais de apoio" OR software OR platform OR platforms
 OR system OR systems OR tool OR tools OR application OR applications OR app OR apps)
```

**Ajuste do protocolo antes da execução final:** o CE2 passou a ter um limite objetivo (menos de cinco páginas),
lido no campo de páginas de cada resultado.

## 3. Execução final (03/12/2026)

- **Quando e como:** em 03/12/2026, das 16:40:52 às 17:09:30, com o `busca.py` e a string final da Seção 2,
  no período de 2018 a 2026.
- **SOL:** a string foi executada nos 188 anais do sitemap do portal (os 190 caminhos, menos `anais` e
  `indice`, que são páginas do portal). Devolveu **452 resultados**, em 64 anais. Os que mais devolveram foram
  o SBIE (72), o WIE (37), o WEI (30), o SBCEB (27), os trabalhos estendidos do CBIE (25), o EduComp (21), o
  SBRLARS (19) e os trabalhos estendidos do SBGames (19).
- **RENOTE:** **35 resultados**. A leitura das páginas de resultado da RENOTE foi refeita às 17:10, porque a
  revista marca o título com outra etiqueta e a primeira leitura não guardou o título nem o endereço. O total
  foi o mesmo.
- **Total:** **487 resultados**, com 487 endereços distintos, sem duplicados entre as duas fontes.
- **Estudos de controle:** os quatro voltaram.
- **Arquivo:** `resultados.csv`, com uma linha por resultado. A data de publicação dos resultados do SOL foi
  lida depois, na página de cada artigo, junto com o resumo e as palavras-chave (`resultados_com_resumo.csv`).

## 4. Busca complementar na web (03/12/2026)

Feita para a literatura que não está nas duas bases, como trabalhos de conclusão de curso em repositórios
institucionais. Os termos da string foram adaptados a um buscador da web, que não aceita a expressão booleana
completa.

**Consulta:**

```
BNCC aplicativo OR plataforma OR site OR ferramenta professores Computação trabalho de conclusão de curso repositório
```

**Resultados devolvidos (16), todos levados à triagem:**
1. https://www.bdm.ufpa.br/bitstreams/3431a758-232c-4ab2-a8fa-161fe29dc3fe/download
2. https://educapes.capes.gov.br/handle/capes/1117873?mode=full
3. https://riut.utfpr.edu.br/jspui/bitstream/1/31863/1/avaliesplataformagerenciamentoavaliacoes.pdf
4. https://bdm.ufpa.br/signposting/describedby/0c73d17c-fa69-47d2-adfd-9c65ca7a19c7 (o registro do item 1)
5. https://educapes.capes.gov.br/handle/capes/1088200?mode=full
6. https://sol.sbc.org.br/index.php/educomp_estendido/article/download/14847/14692
7. https://riut.utfpr.edu.br/jspui/bitstream/1/25897/1/plataformaavaliacaodiagnosticabncc.pdf
8. https://repositorio.unesp.br/bitstreams/c254b1f2-58e5-4aab-b519-61cecfd87c81/download
9. https://repositorio.ufpb.br/jspui/bitstream/123456789/29117/3/GabrielBarretoTavaresdaSilva_TCC.pdf
10. https://sol.sbc.org.br/index.php/erin/article/download/38257/38031
11. https://repositorio.ufms.br/retrieve/7f4b7a26-9fd3-401b-9514-2d3bd492ccfe/29260.pdf
12. https://sol.sbc.org.br/index.php/sbsc_estendido/article/download/35841/35628
13. https://repositorio.unesp.br/bitstreams/c558fb09-2d57-4071-8972-7f6f154949b1/download
14. https://sol.sbc.org.br/index.php/sbie/article/download/31389/31192
15. https://www.inf.ufpr.br/bcc/tcc/2021/2021%20Desenvolvimento%20e%20Avaliação%20da%20Plataforma%20TAEP4.0.pdf
16. https://repository.ufrpe.br/bitstream/123456789/5502/1/tcc_alanjosepavaomarinho.pdf

**Decisões** (detalhadas em `triagem.csv`, linhas W01 a W16, na ordem da lista acima):
- **Incluídos (2):** W01, o BNCC+ (UFPA), e W09, o REFCOM (UFPB).
- **Duplicados (6):** W03, W04 e W07 são cópias de outros resultados da própria busca; W10, W12 e W14 são os
  resultados 110, 309 e 227 da busca no SOL.
- **Sem texto completo (2):** W11 (o endereço devolve "Page not found") e W16 (o repositório da UFRPE não
  respondeu nas tentativas das 16h50 às 23h04 de 03/12/2026).
- **Publicação curta (1):** W06, de uma página.
- **Fora do CI2 (5):** W02, W05, W08, W13 e W15.

## 5. Triagem e seleção (03/12/2026)

**Etapas e números:**

| Etapa | Excluídos | Restam |
|---|---|---|
| Resultados das bases (SOL 452, RENOTE 35) | — | 487 |
| Número de páginas (CE2: menos de cinco) | 57 | 430 |
| Título | 352 | 78 |
| Resumo | 45 | 33 |
| Texto completo | 9 | 24 |
| Busca complementar (16 resultados) | 14 | 2 |
| **Selecionados** | | **26** |

**Como os critérios foram aplicados:**
- **Número de páginas:** lido no campo de páginas de cada resultado. Em 19 resultados ele não pôde ser lido
  automaticamente: 12 não têm o campo, e todos saíram na leitura do título; 7 usam outro traço entre as
  páginas e têm de 8 a 15 páginas.
- **CI1:** o estudo precisa apresentar um site, uma plataforma, um sistema ou um aplicativo, desenvolvido ou
  analisado pelos autores. Saíram as propostas de software ainda não desenvolvido, os estudos que usam
  assistentes de inteligência artificial de uso geral sem desenvolver um software e os materiais que não são
  software.
- **CI2:** entraram os softwares que apoiam o professor a consultar recursos, práticas e atividades, a
  organizar conteúdos (inclusive as ferramentas de autoria em que o professor monta um curso ou uma trilha de
  aprendizagem) e a planejar aulas. Saíram os de avaliação (geração de questões e diagnóstico), os de gestão de
  cursos, os que ensinam um conteúdo específico e os que recomendam materiais ao estudante automaticamente.
- **CE5:** saíram os jogos, os tutores e os ambientes de prática voltados só ao estudante.
- **CE1 no texto completo:** cinco estudos têm o texto completo apenas em bibliotecas de acesso restrito e não
  foram obtidos em 03/12/2026: os resultados 287, 288, 289 e 291 (SBR/LARS, no IEEE Xplore) e 368 (WebMedia,
  na ACM Digital Library).

**Selecionados (26):** os 24 estudos das bases (entre eles os quatro de controle) e os dois da busca
complementar, com o software, a decisão e o motivo em `triagem.csv`. Os dois estudos sobre o EXEMPLIFY-SEE
(resultados 162 e 167) tratam do mesmo software.

**Arquivo `triagem.csv`:** uma linha por resultado das bases (id, fonte, evento, ano, título, autores, páginas e
endereço) e por resultado da busca complementar (W01 a W16), com a etapa em que foi decidido, a decisão, o
critério e o motivo.
