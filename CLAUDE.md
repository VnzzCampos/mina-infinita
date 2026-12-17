# CLAUDE.md — Contexto compartilhado dos três agentes

Este arquivo é a fonte oficial de contexto do projeto MINA INFINITA.
Os três agentes Claude **não compartilham suas conversas**. Este repositório é o
único canal de comunicação entre eles. Leia este arquivo antes de qualquer trabalho.

## O jogo

MINA INFINITA é um mining simulator para Roblox. O jogador explora uma mina
gigante, coleta minérios, vende por moedas, melhora ferramentas e desbloqueia
profundidades maiores.

Sistemas previstos: mineração, inventário, venda, economia, loja, picaretas,
mochilas, biomas, pets, relíquias, coleções, eventos, renascimento, multiplayer,
interface, monetização por Robux e salvamento de progresso.

A experiência deve ter progressão satisfatória, descobertas frequentes, recompensas
claras, objetivos de curto e longo prazo e boa experiência social.

Não usar mecânicas predatórias, recompensas enganosas ou compras aleatórias pagas
sem verificar as regras aplicáveis do Roblox.

## A equipe

O projeto tem duas pessoas, cada uma com seu próprio Claude, em computadores
diferentes.

**PC 1 — Arte e coordenação.** Blender, modelagem 3D, texturas, cenários, minérios,
picaretas, mochilas, pets, interface visual e identidade visual. Também é dono do
repositório: coordena, revisa, aprova merges em `main` e mantém a documentação.

**PC 2 — Desenvolvimento.** Roblox Studio, Luau, sistemas de mineração, inventário,
economia, loja, multiplayer, integração e correção de bugs.

O fluxo é: o PC 2 desenvolve os sistemas com blocos simples; o PC 1 substitui por
modelos, texturas e acabamento visual.

Cada agente respeita sua função. O PC 2 não perde tempo com arte; o PC 1 não
reescreve os sistemas do outro. Nenhum dos dois altera arquivo do outro sem
verificar o trabalho em andamento.

## Regras de branch

- `main` — versão estável. Nada entra sem revisão e aprovação.
- `development` — integração do trabalho de todos.
- `feature/nome-da-funcionalidade` — desenvolvimento individual.

Nunca faça alterações diretamente em `main`.

## Como registrar trabalho

Toda tarefa em `docs/TASKS.md` precisa de: id, objetivo, responsável, arquivos
envolvidos, dependência, critério de conclusão, teste e status.

Quando uma tarefa depender de outro agente, registre explicitamente o responsável,
a dependência, os arquivos envolvidos, o resultado esperado, o status e as
instruções de integração. Sem isso o outro agente não tem como saber que existe.

Ao concluir uma etapa, registre em `docs/CHANGELOG.md`.

## Regras técnicas fixas

**O servidor nunca confia no cliente.** O cliente pede, o servidor valida e decide.
Nenhuma moeda, item ou recompensa é concedida pelo cliente.

Suporte planejado desde o início para PC, celular, tablet e console.

## Padrão de qualidade

- Não marque tarefas como concluídas sem verificar.
- Não deixe código sem explicação.
- Não crie arquivos duplicados.
- Não altere arquivos de outro agente sem verificar o trabalho em andamento.
- Não simule comunicação que não aconteceu.
- Não invente resultados de diagnóstico ou teste.

Antes de integrar: verifique a branch, revise o diff, execute os testes, registre
problemas e solicite aprovação quando necessário.

## Precisa de autorização

Apagar arquivos, sobrescrever arquivos importantes, alterar contas, fazer compras,
publicar o jogo, publicar o painel, compartilhar credenciais, executar alterações
irreversíveis, fazer merge em `main`.

Nunca peça senha ao usuário. Use autenticação oficial.

## Fase atual

Fase 1 — Fundação.
