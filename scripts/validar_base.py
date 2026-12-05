#!/usr/bin/env python3
"""Valida a base estruturada (base/nivel*.yaml).

Uso: python3 scripts/validar_base.py [--links]
  --links  confere também se cada referência responde (HTTP 200).
Saída final: "50 técnicas OK, 0 erros" quando tudo passa.
"""
import pathlib
import re
import subprocess
import sys

import yaml

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CAMPOS = ["n", "slug", "en", "pt", "dificuldade", "tipo", "status", "resumo", "problema",
          "como_funciona", "passos", "codigo", "exemplo", "antes", "depois", "beneficios",
          "riscos", "compat", "teste", "refs", "short"]
TIPOS = {"nativo", "prompt", "pratica", "externo"}
STATUS = {"estavel", "beta", "previa", "experimental"}
TESTE = {"testado", "usado", "documentado"}
POR_NIVEL = {1: 10, 2: 8, 3: 11, 4: 10, 5: 11}
DOMINIOS_OK = ("code.claude.com", "platform.claude.com", "docs.anthropic.com", "anthropic.com",
               "claude.com", "github.com/anthropics")
# Nada do vídeo de origem: autor, pessoas citadas, mods/skills dele, patrocinador.
PROIBIDOS = re.compile(r"hdFfDdPXRVk|\bClay\b|Herc|Grill ?Me|Cache ?Keeper|Goal ?Meter|Collision ?Guard|"
                       r"Lance Martin|Boris|Cherny|Willison|Pocock|Lydia|Hallie|AOS starter|roast room|"
                       r"Grokbot|Free School", re.I)


def carregar():
    niveis = []
    for arq in sorted((RAIZ / "base").glob("nivel*.yaml")):
        niveis.append(yaml.safe_load(arq.read_text(encoding="utf-8")))
    return niveis


def main():
    checar_links = "--links" in sys.argv
    erros = []
    niveis = carregar()
    todas = []
    for nv in niveis:
        num = nv["nivel"]
        ts = nv["tecnicas"]
        if len(ts) != POR_NIVEL.get(num, -1):
            erros.append(f"nível {num}: {len(ts)} técnicas, esperado {POR_NIVEL.get(num)}")
        for t in ts:
            t["_nivel"] = num
            todas.append(t)
    numeros = [t.get("n") for t in todas]
    if numeros != list(range(1, 51)):
        erros.append(f"numeração fora de ordem: {numeros}")
    slugs = [t.get("slug") for t in todas]
    if len(set(slugs)) != len(slugs):
        erros.append("slug repetido")
    urls = set()
    for t in todas:
        rot = f"#{t.get('n')} {t.get('slug')}"
        for c in CAMPOS:
            if c not in t or t[c] in (None, "", []):
                erros.append(f"{rot}: falta {c}")
        if t.get("tipo") not in TIPOS:
            erros.append(f"{rot}: tipo inválido {t.get('tipo')}")
        if t.get("status") not in STATUS:
            erros.append(f"{rot}: status inválido {t.get('status')}")
        if t.get("dificuldade") not in (1, 2, 3):
            erros.append(f"{rot}: dificuldade inválida")
        teste = t.get("teste") or {}
        if teste.get("estado") not in TESTE or not teste.get("nota"):
            erros.append(f"{rot}: teste incompleto")
        refs = t.get("refs") or []
        if not any(any(d in r.get("u", "") for d in DOMINIOS_OK) for r in refs):
            erros.append(f"{rot}: nenhuma referência Anthropic")
        for r in refs:
            urls.add(r["u"])
        for cod in t.get("codigo") or []:
            if not cod.get("texto") or not cod.get("rotulo"):
                erros.append(f"{rot}: bloco de código incompleto")
        sh = t.get("short") or {}
        if not sh.get("gancho") or not sh.get("fala"):
            erros.append(f"{rot}: short incompleto")
        texto = yaml.safe_dump(t, allow_unicode=True)
        m = PROIBIDOS.search(texto)
        if m:
            erros.append(f"{rot}: termo proibido '{m.group(0)}'")
    if checar_links:
        for u in sorted(urls):
            r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-L",
                                "--max-time", "20", u.split("#")[0]], capture_output=True, text=True)
            if r.stdout.strip() != "200":
                erros.append(f"link {r.stdout.strip()}: {u}")
    for e in erros:
        print("ERRO", e)
    print(f"{len(todas)} técnicas {'OK' if not erros else 'com problema'}, {len(erros)} erros"
          + (f", {len(urls)} links conferidos" if checar_links else ""))
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
