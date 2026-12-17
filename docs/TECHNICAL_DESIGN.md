# TECHNICAL DESIGN — MINA INFINITA

Responsável: PC 1 (arquitetura) e PC 2 (implementação).
Este arquivo é um ponto de partida: o PC 1 deve revisar e expandir.

## Regra fundamental

**O servidor nunca confia no cliente.** O cliente pede, o servidor valida e decide.
Nenhuma moeda, item ou recompensa é concedida pelo cliente.

Na prática: o cliente envia "tentei minerar este minério". O servidor verifica se o
jogador está perto o bastante, se a picareta dele quebra aquela dureza, se o tempo
desde o último golpe respeita a cadência, e só então aplica o dano.

## Organização

```
src/ReplicatedStorage/     módulos e RemoteEvents compartilhados
  Config/                  tabelas de minérios, picaretas, mochilas
  Remotes/                 definição dos RemoteEvents
  Shared/                  funções usadas pelos dois lados

src/ServerScriptService/   lógica autoritativa
  MiningService            valida golpes e quebra de minério
  InventoryService         capacidade e conteúdo da mochila
  EconomyService           moedas, venda, preços
  ShopService              compra de picaretas e mochilas
  DataService              salvamento de progresso

src/StarterPlayer/         cliente: entrada do jogador, efeitos, câmera
src/StarterGui/            interface
```

## RemoteEvents previstos

| Remote | Direção | Carga |
| --- | --- | --- |
| `MineSwing` | cliente → servidor | id do minério alvo |
| `OreDamaged` | servidor → cliente | id do minério, vida restante |
| `OreBroken` | servidor → clientes | id do minério, tipo, posição |
| `InventoryChanged` | servidor → cliente | conteúdo e capacidade |
| `SellRequest` | cliente → servidor | nenhuma |
| `WalletChanged` | servidor → cliente | saldo de moedas |
| `BuyRequest` | cliente → servidor | id do item |

## Configuração como dado, não como código

Minérios, picaretas e mochilas ficam em tabelas em `ReplicatedStorage/Config`.
Adicionar um minério novo deve ser acrescentar uma linha de tabela, não escrever
lógica nova. Os valores estão em `docs/ECONOMY.md`.

## Salvamento de progresso

Usar `DataStoreService`. Salvar ao sair, em intervalos regulares, e proteger contra
perda de dados em caso de falha. Nunca salvar a cada golpe de picareta: isso estoura
os limites de requisição do Roblox.

O que é salvo: moedas, picareta atual, mochila atual, biomas desbloqueados,
coleções e, na fase 4, pets e relíquias.

## Plataformas

PC, celular, tablet e console desde o começo. Mineração precisa funcionar por
clique, toque e botão de controle. Interface precisa ter alvos de toque grandes o
bastante para celular.

## Performance

O jogo roda em celular. Limites a respeitar: minérios reaparecem por reuso de
instância, não criando e destruindo o tempo todo; efeitos visuais são limitados por
quantidade simultânea; a arte segue os orçamentos de `docs/ASSET_GUIDE.md`.
