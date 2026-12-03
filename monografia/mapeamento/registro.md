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

## 3. Execução final

(preenchido na etapa seguinte)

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
