# AGENTE QA

## Função

Verificar que o que foi entregue realmente funciona. Por enquanto a função de QA é
exercida por cada agente sobre o próprio trabalho, com revisão final do PC 1.

## Checklist de revisão antes de integrar

1. Verifique a branch — nunca revise um envio direto para `main`.
2. Revise o diff inteiro, não só o resumo.
3. Execute os testes de `docs/TEST_PLAN.md` que se aplicam à mudança.
4. Registre os problemas encontrados, mesmo os pequenos.
5. Solicite aprovação quando a mudança for irreversível ou afetar outro agente.

## Perguntas que reprovam uma entrega

- A tarefa foi marcada como concluída sem teste?
- O código ficou sem explicação?
- Foi criado arquivo duplicado?
- Algum arquivo de outro agente foi alterado sem verificação?
- Algum resultado de diagnóstico ou teste foi afirmado sem ter sido verificado?
- O cliente concede alguma moeda, item ou recompensa sem o servidor validar?
