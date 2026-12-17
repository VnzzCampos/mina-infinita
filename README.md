# MINA INFINITA

Jogo de mineração para Roblox, desenvolvido por três pessoas em três computadores,
cada uma com um agente Claude especializado.

## O jogo

O jogador explora uma mina gigante, coleta minérios, vende, melhora picareta e
mochila, desbloqueia biomas mais profundos e coleciona pets e relíquias.

Gênero: mining simulator com exploração subterrânea, RPG leve, colecionáveis e
eventos multiplayer.

## Equipe

| PC | Função | Responsabilidade | Branch |
| --- | --- | --- | --- |
| PC 1 | Arte e coordenação | Blender, modelagem, texturas, identidade visual, repositório | `feature/design-identidade-visual` |
| PC 2 | Desenvolvimento | Roblox Studio, Luau, sistemas do jogo | `feature/sistema-mineracao` |

O PC 2 desenvolve os sistemas com blocos simples. O PC 1 substitui por modelos,
texturas e acabamento visual.

## Como começar

1. Clone o repositório e entre na pasta.
2. Leia `CLAUDE.md` — é o contexto compartilhado entre os três agentes.
3. Leia o arquivo da sua função em `agents/`.
4. Veja suas tarefas em `docs/TASKS.md`.
5. Crie ou entre na sua branch. Nunca trabalhe direto em `main`.

## Estrutura

```
docs/            documentação oficial do projeto
agents/          instruções de cada função
src/             código Luau do jogo, espelhando a hierarquia do Roblox
assets/          arquivos de arte: Blender, modelos, minérios, pets, cenários, UI
control-center/  painel web central
local-agent/     cliente local que reporta status ao painel
tests/           testes
setup/           scripts de configuração para duplo clique
```

## Fase atual

**Fase 1 — Fundação.** Infraestrutura, documentação, configuração dos ambientes.
