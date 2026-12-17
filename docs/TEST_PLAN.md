# TEST PLAN — MINA INFINITA

Nenhuma tarefa é marcada como concluída sem o teste correspondente ter sido
executado e o resultado registrado.

## Testes de arte (PC 3)

| Teste | Como | Resultado esperado |
| --- | --- | --- |
| Escala | Importar o asset no Studio ao lado de um avatar | Tamanho bate com o alvo em `ASSET_GUIDE.md` |
| Orientação | Olhar o asset no Studio sem girar nada | Aponta para o lado certo |
| Origem | Mover o asset no Studio | Gira e posiciona pelo ponto certo |
| Polígonos | Conferir a contagem no Blender | Dentro do orçamento |
| Legibilidade | Ver o asset de longe e no escuro | Dá para distinguir dos outros |
| Celular | Ver numa tela pequena | Silhueta ainda legível |

## Testes de sistema (PC 2)

| Teste | Como | Resultado esperado |
| --- | --- | --- |
| Mineração | Golpear um minério até quebrar | Vida cai, minério quebra, item cai |
| Autoridade do servidor | Tentar conceder moeda pelo cliente | Servidor recusa |
| Capacidade | Encher a mochila | Para de aceitar no limite e avisa |
| Venda | Vender a mochila cheia | Moedas aumentam no valor correto |
| Salvamento | Sair e voltar | Progresso preservado |
| Multiplayer | Dois jogadores no Studio | Nenhum vê o minério do outro quebrado errado |
| Plataformas | Testar clique, toque e controle | Mineração funciona nos três |

## Testes de integração (PC 1)

| Teste | Como | Resultado esperado |
| --- | --- | --- |
| Clone | Clonar o repositório numa máquina limpa | Estrutura completa |
| Branch | Criar branch e enviar | Não afeta `main` |
| Documentação | Pessoa nova lê `CLAUDE.md` | Entende o projeto sem perguntar |

## Registro

Todo teste executado vira uma linha em `docs/CHANGELOG.md` com data, quem testou,
o que testou e o resultado — inclusive quando falha. Teste que falhou e não foi
registrado vira bug esquecido.
