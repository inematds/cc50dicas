# 48 · Sandbox, isolamento de segurança (Sandboxing)

Nível 5 — Engenharia e automação · avançado · recurso nativo · estável · teste: documentado

Página: https://inematds.github.io/cc50dicas/guia/t/48-sandbox.html

## Resumo rápido
O sandbox limita quais arquivos e quais endereços de rede os comandos do Claude alcançam. Mesmo que algo passe pelas outras proteções, fica preso na fronteira.

## Qual problema resolve
Um comando inesperado lê arquivos fora do projeto ou manda dados para um site desconhecido.

## Como funciona
O sandbox do Bash usa o Seatbelt no macOS e o bubblewrap no Linux, com base no pacote aberto sandbox-runtime da Anthropic. Vem desligado; /sandbox liga e configura. Para isolar tudo, rode o Claude Code dentro de contêiner, dev container ou máquina virtual.

## Como usar
1. Rode /sandbox e siga a configuração.
2. Libere só as pastas e domínios necessários.
3. Para tarefas de risco (código de terceiros), use um contêiner.

**Ligar e configurar**

```text
/sandbox
```

**No settings.json**

```json
{ "sandbox": { "enabled": true } }
```

## Exemplo prático
Com o sandbox, um script que tenta acessar um domínio fora da lista é barrado na rede.

## Antes e depois
- **Antes:** Comandos com o mesmo acesso que você.
- **Depois:** Comandos presos a uma fronteira definida.

## Benefícios
- Camada de defesa que não depende do modelo.
- Permite liberar mais autonomia com menos risco.

## Riscos e limitações
- Pode quebrar ferramentas que precisam de acesso amplo; ajuste a fronteira.

## Compatibilidade
macOS e Linux/WSL2 (Linux precisa de bubblewrap).

## Resultado do teste
**documentado** — Mecanismo conferido em sandboxing e sandbox-environments em 05/12/2026; não ligado nesta máquina.

## Referências
- [Configure the sandboxed Bash tool](https://code.claude.com/docs/en/sandboxing)
- [Choose a sandbox environment](https://code.claude.com/docs/en/sandbox-environments)
