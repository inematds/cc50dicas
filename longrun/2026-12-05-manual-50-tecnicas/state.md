# Estado — atualizado 2026-12-05 (após compactação)

## Funciona
- base/nivel1-5.yaml (PT) + en/ + es/; validar_base.py --links: 50 OK, 0 erros
- site guia/ PT/EN/ES (153 páginas + imprimir), PDFs pt/en/es, tecnicas/, prompts/, banners (6, conferidos)
- repo público inematds/cc50dicas (main), GitHub Pages ligado
- gerar_roteiros.py → videos/individuais/NN-slug/{roteiro.yaml,post.json}; piloto #27 renderizado (30,8 s, voz Nei)

## Falta
- piloto #27: corrigir fala "deny no settings" (Whisper ouviu "de Nino Settings") e cor da legenda (vermelho → amarelo #FACC15)
- render dos 50 shorts; promo <30 s; vídeo principal 16:9 e 5 de nível
- fila x3 (lives3; promo lives1/3/4/7/8); portal; Telegram INEMA.CCODE; revisor independente do guia
- perguntas ao Nei: vídeos EN para onde; avatar ou só voz; 112 vídeos agora ou PT primeiro

## Como retomar
```
cd ~/projetos/cc50dicas
python3 scripts/validar_base.py && python3 scripts/gerar_roteiros.py 27
cd ~/projetos/cardshorts && ~/projetos/wifi/scripts/fila-vaga gpu cc50 -- python3 cardshorts.py montar ~/projetos/cc50dicas/videos/individuais/27-regras-deny/roteiro.yaml
```
