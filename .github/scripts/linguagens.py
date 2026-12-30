"""Gera metrics/languages.svg: as linguagens do código escrito para os repositórios públicos.

Só biblioteca padrão. Precisa do git. Uso, da raiz do repositório:
    python .github/scripts/linguagens.py              baixa os repositórios e gera o gráfico
    python .github/scripts/linguagens.py PASTA        usa cópias já baixadas em PASTA

O que entra: arquivos de código, células de código dos notebooks (como Python) e R Markdown (como R).
O que não entra: bibliotecas de terceiros, arquivos gerados por programa e apps de exemplo dos testes.
"""
import json
import os
import subprocess
import sys
import tempfile
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path

USUARIO = "lucasmnzs"
SAIDA = Path("metrics/languages.svg")

LINGUAGENS = {
    ".py": "Python", ".r": "R", ".rmd": "R", ".js": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript",
    ".jsx": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript", ".html": "HTML", ".css": "CSS",
    ".sql": "SQL", ".sh": "Shell", ".ps1": "PowerShell",
}
CORES = {
    "Python": "#4B9CD9", "R": "#6FA8FF", "JavaScript": "#F7DF1E", "TypeScript": "#3178C6", "HTML": "#F0653A",
    "CSS": "#A97BE0", "SQL": "#2EC4A6", "Shell": "#89E051", "PowerShell": "#8AA4D6", "Outras": "#8FA3AD",
}
# Pastas que não são código próprio, em qualquer repositório
PASTAS_FORA = {".git", ".claude", "vendor", "terceiros", "node_modules", "dist", "build", ".venv", "ort", "evals"}
# Arquivos escritos por programa: repositório/caminho
GERADOS = {
    "Estruturacao-de-Agentes-LangChain-LangGraph/loja-animada.html",
    "Estruturacao-de-Agentes-LangChain-LangGraph/jogo/index.html",
    "Estruturacao-de-Agentes-LangChain-LangGraph/nuvem/dados.js",
}
MAIORES = 8  # as demais, e as que não chegam a 1%, viram "Outras"


def repositorios():
    """Nomes dos repositórios públicos, sem cópias (forks) e sem o do próprio perfil."""
    nomes, pagina = [], 1
    while True:
        pedido = urllib.request.Request(
            f"https://api.github.com/users/{USUARIO}/repos?per_page=100&page={pagina}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "grafico-de-linguagens"})
        if os.environ.get("GITHUB_TOKEN"):
            pedido.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
        with urllib.request.urlopen(pedido, timeout=30) as resposta:
            lote = json.load(resposta)
        nomes += [r["name"] for r in lote if not r["fork"] and not r["private"] and r["name"] != USUARIO and r["size"]]
        if len(lote) < 100:
            return nomes
        pagina += 1


def baixar(nome, pasta):
    # check=True: se um repositório falhar, o gráfico antigo fica como está, em vez de sair incompleto
    subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{USUARIO}/{nome}.git", str(pasta / nome)],
                   check=True, timeout=180)


def tamanho(arquivo):
    """(linguagem, bytes de código) de um arquivo, ou None."""
    tipo = arquivo.suffix.lower()
    if tipo == ".ipynb":
        celulas = json.loads(arquivo.read_text(encoding="utf-8")).get("cells", [])
        codigo = "".join("".join(c["source"]) for c in celulas if c["cell_type"] == "code")
        return "Python", len(codigo.encode())
    if tipo in LINGUAGENS and not arquivo.name.lower().endswith((".min.js", ".min.mjs", ".min.css", ".d.ts")):
        return LINGUAGENS[tipo], arquivo.stat().st_size
    return None


def contar(pasta):
    total = Counter()
    for arquivo in pasta.rglob("*"):
        caminho = arquivo.relative_to(pasta)
        if not arquivo.is_file() or arquivo.is_symlink() or PASTAS_FORA & set(caminho.parts) or caminho.as_posix() in GERADOS:
            continue
        medido = tamanho(arquivo)
        if medido:
            total[medido[0]] += medido[1]
    return total


def porcentagens(total):
    soma = sum(total.values())
    partes = [(nome, 100 * v / soma) for nome, v in total.most_common()]
    grandes = [(nome, p) for nome, p in partes[:MAIORES] if p >= 1]
    resto = 100 - sum(p for _, p in grandes)
    return grandes + ([("Outras", resto)] if resto > 0.05 else [])


def numero(p):
    return "menos de 1%" if p < 1 else f"{p:.0f}%"


def desenhar(partes, repos):
    largura, margem = 720, 32
    util = largura - 2 * margem
    colunas, passo = 3, 38
    linhas = -(-len(partes) // colunas)
    altura = 128 + linhas * passo + 34
    resumo = ", ".join(f"{n} {numero(p)}" for n, p in partes)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" width="{largura}" height="{altura}" '
         f'role="img" aria-label="{escape("Linguagens do meu código: " + resumo, quote=True)}">',
         '<defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f2027"/>'
         '<stop offset=".5" stop-color="#203a43"/><stop offset="1" stop-color="#2c5364"/></linearGradient>'
         f'<clipPath id="b"><rect x="{margem}" y="78" width="{util}" height="16" rx="8"/></clipPath></defs>',
         '<style>text{font-family:"Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif;fill:#fff}'
         '.t{font-size:21px;font-weight:600}.n{font-size:16px}.p{font-size:16px;font-weight:700}'
         '.l{font-size:12.5px;fill:#c3d3da}</style>',
         f'<rect width="{largura}" height="{altura}" rx="14" fill="url(#f)"/>',
         f'<text class="t" x="{margem}" y="50">Linguagens do meu código</text>', '<g clip-path="url(#b)">']
    x = margem
    for nome, p in partes:
        w = util * p / 100
        s.append(f'<rect x="{x:.2f}" y="78" width="{w + .5:.2f}" height="16" fill="{CORES[nome]}"/>')
        x += w
    s.append("</g>")
    for i, (nome, p) in enumerate(partes):
        cx = margem + (i % colunas) * util / colunas
        cy = 134 + (i // colunas) * passo
        s.append(f'<circle cx="{cx + 6:.0f}" cy="{cy - 5}" r="6" fill="{CORES[nome]}"/>'
                 f'<text class="n" x="{cx + 22:.0f}" y="{cy}">{nome}</text>'
                 f'<text class="p" x="{cx + 128:.0f}" y="{cy}">{numero(p)}</text>')
    s.append(f'<text class="l" x="{margem}" y="{altura - 22}">Em {repos} repositórios públicos, por tamanho. '
             'Notebooks contam como Python. Sem bibliotecas nem arquivos gerados.</text></svg>')
    return "\n".join(s) + "\n"


def main():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temporaria:
        if len(sys.argv) > 1:
            pasta = Path(sys.argv[1])
        else:
            pasta = Path(temporaria)
            with ThreadPoolExecutor(4) as fila:
                list(fila.map(lambda n: baixar(n, pasta), repositorios()))
        repos = sum(1 for p in pasta.iterdir() if p.is_dir())
        total = contar(pasta)
    if not total:
        sys.exit("Nenhum código encontrado: o gráfico antigo foi mantido.")
    partes = porcentagens(total)
    SAIDA.parent.mkdir(exist_ok=True)
    SAIDA.write_text(desenhar(partes, repos), encoding="utf-8", newline="\n")
    print(repos, "repositórios:", ", ".join(f"{n} {p:.1f}%" for n, p in partes))


if __name__ == "__main__":
    main()
