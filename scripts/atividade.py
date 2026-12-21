#!/usr/bin/env python3
"""Gera os cartões de atividade do perfil (terminal com `git log`).

Lê os 5 commits mais recentes dos repositórios públicos (sem forks) do usuário
pela API pública do GitHub e escreve quatro SVGs na pasta de saída:
atividade.svg / atividade-dark.svg (português) e
atividade-en.svg / atividade-en-dark.svg (inglês).

Uso: python3 scripts/atividade.py [pasta_de_saida]
Variáveis: GITHUB_REPOSITORY_OWNER (usuário), GITHUB_TOKEN (opcional, só aumenta o limite da API),
ATIVIDADE_REPOS (opcional, lista de repositórios separados por vírgula, para testar sem listar).
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

USUARIO = os.environ.get("GITHUB_REPOSITORY_OWNER", "ZaionLuz")
PERFIL = USUARIO  # o repositório do perfil tem o mesmo nome do usuário e fica de fora
QTD = 5
MAX_MSG = 52
LARGURA, ALTURA = 860, 232

TEMAS = {
    "claro": dict(fundo="#F8F0F6", barra="#EBDDE8", borda="#D9BFD3", titulo="#6E3560", prompt="#8A2E6E",
                  repo="#6B2D8F", msg="#3A1030", tempo="#7A5A92", ponto="#ED4971", comando="#411630"),
    "escuro": dict(fundo="#1E0715", barra="#2C0B1C", borda="#5A2A4C", titulo="#B58DDA", prompt="#C48DF0",
                   repo="#C48DF0", msg="#F1DDF8", tempo="#9C7DB5", ponto="#ED4971", comando="#E3C4F5"),
}
TEXTOS = {
    "pt": dict(titulo="No que estou trabalhando agora", vazio="nenhum commit público recente"),
    "en": dict(titulo="What I'm working on", vazio="no recent public commits"),
}


def api(caminho):
    req = urllib.request.Request(f"https://api.github.com{caminho}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "atividade-perfil"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def ultimos_commits():
    fixos = os.environ.get("ATIVIDADE_REPOS")  # lista manual (teste local), ex.: "Portifolio,Calc-Num"
    if fixos:
        repos = [{"name": n.strip(), "fork": False, "private": False} for n in fixos.split(",") if n.strip()]
    else:
        repos = api(f"/users/{USUARIO}/repos?type=owner&sort=pushed&per_page=15")
    commits = []
    for r in repos:
        if r["fork"] or r["private"] or r["name"].lower() == PERFIL.lower():
            continue
        try:
            lista = api(f"/repos/{USUARIO}/{r['name']}/commits?author={USUARIO}&per_page={QTD}")
        except Exception:
            continue
        for c in lista:
            msg = c["commit"]["message"].splitlines()[0].strip()
            if len(c.get("parents", [])) > 1 or msg.startswith("Merge "):
                continue  # commits de merge não dizem o que foi feito
            when = c["commit"]["author"]["date"]
            commits.append((datetime.fromisoformat(when.replace("Z", "+00:00")), r["name"], msg))
    commits.sort(key=lambda c: c[0], reverse=True)
    return commits[:QTD]


def ha(quando, lang, agora):
    s = max(0, int((agora - quando).total_seconds()))
    for limite, un_pt, un_en in ((60, None, None), (3600, "minuto", "minute"), (86400, "hora", "hour"),
                                 (604800, "dia", "day"), (2592000, "semana", "week"), (31536000, "mês", "month")):
        if s < limite:
            if un_pt is None:
                return "agora há pouco" if lang == "pt" else "just now"
            div = {"minuto": 60, "hora": 3600, "dia": 86400, "semana": 604800, "mês": 2592000}[un_pt]
            n = max(1, s // div)
            if lang == "pt":
                un = un_pt if n == 1 else ("meses" if un_pt == "mês" else un_pt + "s")
                return f"há {n} {un}"
            return f"{n} {un_en}{'' if n == 1 else 's'} ago"
    n = s // 31536000
    return f"há {n} ano{'s' if n > 1 else ''}" if lang == "pt" else f"{n} year{'s' if n > 1 else ''} ago"


def cortar(txt, n=MAX_MSG):
    return txt if len(txt) <= n else txt[: n - 1].rstrip() + "…"


def svg(commits, lang, tema, agora):
    c, t = TEMAS[tema], TEXTOS[lang]
    mono = "font-family=\"'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace\""
    linhas = []
    if not commits:
        linhas.append(f'<text x="28" y="108" {mono} font-size="14" fill="{c["tempo"]}">{escape(t["vazio"])}</text>')
    for i, (quando, repo, msg) in enumerate(commits):
        y = 108 + i * 30
        ponto = (f'<circle cx="34" cy="{y-5}" r="4" fill="{c["ponto"]}"/>' if i else
                 f'<circle cx="34" cy="{y-5}" r="4" fill="{c["ponto"]}"/>'
                 f'<circle class="pulso" cx="34" cy="{y-5}" r="4" fill="none" stroke="{c["ponto"]}" stroke-width="1.5"/>')
        if i:
            ponto = f'<circle cx="34" cy="{y-5}" r="3" fill="{c["prompt"]}" opacity=".55"/>'
        linhas.append(
            f'<g class="l" style="--i:{i}">{ponto}'
            f'<text x="52" y="{y}" {mono} font-size="14" fill="{c["repo"]}" font-weight="600">{escape(repo)}</text>'
            f'<text x="222" y="{y}" {mono} font-size="14" fill="{c["msg"]}" xml:space="preserve">{escape(cortar(msg))}</text>'
            f'<text x="{LARGURA-28}" y="{y}" {mono} font-size="13" fill="{c["tempo"]}" text-anchor="end">{escape(ha(quando, lang, agora))}</text></g>')
    alt_h = max(ALTURA, 108 + max(len(commits), 1) * 30 + 6)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{LARGURA}" height="{alt_h}" viewBox="0 0 {LARGURA} {alt_h}" role="img" aria-labelledby="t d">
<title id="t">{escape(t["titulo"])}</title><desc id="d">{escape("; ".join(f"{r}: {m} ({ha(q, lang, agora)})" for q, r, m in commits) or t["vazio"])}</desc>
<style>
.l{{opacity:1}} .pulso{{opacity:0}}
@media (prefers-reduced-motion: no-preference){{
.l{{opacity:0;animation:entra .4s ease-out forwards;animation-delay:calc(.3s + var(--i)*.35s)}}
.pulso{{opacity:1;transform-box:fill-box;transform-origin:center;animation:pulsa 1.8s ease-out infinite;animation-delay:1s}}
}}
@keyframes entra{{from{{opacity:0;transform:translateX(-6px)}}to{{opacity:1;transform:none}}}}
@keyframes pulsa{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(3);opacity:0}}}}
</style>
<rect width="{LARGURA}" height="{alt_h}" rx="14" fill="{c["fundo"]}" stroke="{c["borda"]}"/>
<path d="M0 44V14A14 14 0 0 1 14 0H{LARGURA-14}A14 14 0 0 1 {LARGURA} 14V44Z" fill="{c["barra"]}"/>
<circle cx="26" cy="22" r="5" fill="#ED4971"/><circle cx="44" cy="22" r="5" fill="#C48DF0"/><circle cx="62" cy="22" r="5" fill="#8F6BB0"/>
<text x="{LARGURA/2}" y="27" {mono} font-size="12" fill="{c["titulo"]}" text-anchor="middle">{escape(t["titulo"])}</text>
<text x="28" y="76" {mono} font-size="14" fill="{c["prompt"]}">$ <tspan fill="{c["comando"]}">git log --oneline</tspan></text>
{"".join(linhas)}
</svg>'''


def main():
    saida = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
    saida.mkdir(parents=True, exist_ok=True)
    commits = ultimos_commits()
    agora = datetime.now(timezone.utc)
    nomes = {("pt", "claro"): "atividade.svg", ("pt", "escuro"): "atividade-dark.svg",
             ("en", "claro"): "atividade-en.svg", ("en", "escuro"): "atividade-en-dark.svg"}
    for (lang, tema), nome in nomes.items():
        (saida / nome).write_text(svg(commits, lang, tema, agora), encoding="utf-8")
    for q, r, m in commits:
        print(f"{r:22} {ha(q, 'pt', agora):14} {m}")


if __name__ == "__main__":
    main()
