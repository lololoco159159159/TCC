"""Executa a string do mapeamento sistemático nas bases do protocolo.

Fontes:
- SOL (SBC OpenLib): a busca geral do portal exige login, então a string é executada na busca pública de
  cada evento, um a um. A lista de eventos vem do sitemap do portal.
- RENOTE: a busca pública da revista.

Uso:
    python3 busca.py --consulta 'BNCC AND ferramenta' --saida resultados.csv            # todas as fontes
    python3 busca.py --consulta '...' --eventos educomp,wei --saida piloto.csv          # só alguns eventos do SOL
    python3 busca.py --resumos resultados.csv --saida resultados_com_resumo.csv        # resumos, para a triagem

Saída: um CSV com uma linha por resultado (fonte, evento, título, autores, páginas, data, endereço) e, na tela,
o total de cada fonte.
"""
import argparse
import csv
import html
import re
import sys
import time
import urllib.parse
import urllib.request

AGENTE = 'Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0'
SOL = 'https://sol.sbc.org.br/index.php'
RENOTE = 'https://seer.ufrgs.br/index.php/renote'
PAUSA = 1.5  # segundos entre consultas
PERIODO = {'dateFromYear': '2018', 'dateFromMonth': '1', 'dateFromDay': '1',
           'dateToYear': '2026', 'dateToMonth': '12', 'dateToDay': '31'}


def baixar(url, tentativas=6):
    for i in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': AGENTE})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:  # rede instável: tenta de novo, com pausas crescentes (5 s a 60 s)
            if i == tentativas - 1:
                raise
            time.sleep(min(60, 5 * 2 ** i))


def texto(fragmento):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', fragmento)).split())


def eventos_sol():
    """Os caminhos dos anais do SOL, lidos do sitemap do portal ('anais' e 'indice' são páginas do portal)."""
    mapa = baixar(SOL + '/index/sitemap')
    caminhos = sorted(set(re.findall(r'https://sol\.sbc\.org\.br/index\.php/([a-z0-9_]+)/sitemap', mapa)))
    return [c for c in caminhos if c not in ('anais', 'indice')]


def buscar(base, consulta):
    """Todos os resultados da busca pública de uma revista ou de um evento (OJS), página a página."""
    resultados, total, pagina = [], 0, 1
    while True:
        params = {'query': consulta, **PERIODO, 'searchPage': str(pagina)}
        pagina_html = baixar(base + '/search/search?' + urllib.parse.urlencode(params))
        m = re.search(r'\d+\s+a\s+\d+\s+de\s+(\d+)\s+itens', texto(pagina_html))
        total = int(m.group(1)) if m else 0
        # cada resultado vai de um bloco "obj_article_summary" ao seguinte; o título está em <div class="title">
        # no SOL e em <h3 class="title"> na RENOTE
        for bloco in re.split(r'<div class="obj_article_summary">', pagina_html)[1:]:
            link = re.search(r'<a [^>]*href="([^"]+/article/view/\d+)"', bloco)
            titulo = re.search(r'class="title">\s*<a[^>]*>(.*?)</a>', bloco, re.S)
            autores = re.search(r'<div class="authors">(.*?)</div>', bloco, re.S)
            paginas = re.search(r'<div class="pages">(.*?)</div>', bloco, re.S)
            data = re.search(r'<div class="published">(.*?)</div>', bloco, re.S)
            resultados.append({
                'titulo': texto(titulo.group(1)) if titulo else '',
                'autores': texto(autores.group(1)) if autores else '',
                'paginas': texto(paginas.group(1)) if paginas else '',
                'data': texto(data.group(1)) if data else '',
                'url': link.group(1) if link else '',
            })
        time.sleep(PAUSA)
        if len(resultados) >= total or pagina >= 40:
            return total, resultados
        pagina += 1


def resumos(entrada, saida):
    """Lê, para cada resultado, o resumo e as palavras-chave da página do artigo (para a triagem)."""
    with open(entrada, encoding='utf-8') as f:
        linhas = list(csv.DictReader(f))
    for i, r in enumerate(linhas, 1):
        pagina = baixar(r['url'])
        bloco = re.search(r'<(?:section|div) class="item abstract">(.*?)</(?:section|div)>', pagina, re.S)
        chaves = re.search(r'<(?:section|div) class="item keywords">(.*?)</(?:section|div)>', pagina, re.S)
        r['resumo'] = re.sub(r'^(Resumo|Abstract)\s+', '', texto(bloco.group(1))) if bloco else ''
        r['palavras_chave'] = re.sub(r'^Palavras-chave:\s*', '', texto(chaves.group(1))) if chaves else ''
        data = re.search(r'<meta name="citation_date" content="([^"]+)"', pagina)
        if data:
            r['data'] = data.group(1).replace('/', '-')
        print(f'[{i}/{len(linhas)}] {r["titulo"][:70]}', file=sys.stderr)
        time.sleep(PAUSA)
    with open(saida, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--consulta')
    ap.add_argument('--saida', required=True)
    ap.add_argument('--eventos', help='só estes eventos do SOL, separados por vírgula (busca piloto)')
    ap.add_argument('--sem-renote', action='store_true')
    ap.add_argument('--so-renote', action='store_true', help='só a RENOTE')
    ap.add_argument('--resumos', help='CSV de resultados: grava em --saida o mesmo CSV com resumo e palavras-chave')
    a = ap.parse_args()
    if a.resumos:
        resumos(a.resumos, a.saida)
        return
    if not a.consulta:
        ap.error('--consulta é obrigatória na busca')

    eventos = [] if a.so_renote else (a.eventos.split(',') if a.eventos else eventos_sol())
    linhas, totais = [], {}
    for i, ev in enumerate(eventos, 1):
        total, res = buscar(f'{SOL}/{ev}', a.consulta)
        totais[f'SOL/{ev}'] = total
        linhas += [{'fonte': 'SOL', 'evento': ev, **r} for r in res]
        print(f'[{i}/{len(eventos)}] SOL/{ev}: {total}', file=sys.stderr)
    if not a.sem_renote and not a.eventos:
        total, res = buscar(RENOTE, a.consulta)
        totais['RENOTE'] = total
        linhas += [{'fonte': 'RENOTE', 'evento': 'renote', **r} for r in res]
        print(f'RENOTE: {total}', file=sys.stderr)

    with open(a.saida, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['fonte', 'evento', 'titulo', 'autores', 'paginas', 'data', 'url'])
        w.writeheader()
        w.writerows(linhas)
    print(f'eventos consultados: {len(eventos)}; resultados: {len(linhas)}; '
          f'SOL: {sum(v for k, v in totais.items() if k.startswith("SOL/"))}; RENOTE: {totais.get("RENOTE", "-")}')
    for k, v in sorted(totais.items()):
        if v:
            print(f'  {k}: {v}')


if __name__ == '__main__':
    main()
