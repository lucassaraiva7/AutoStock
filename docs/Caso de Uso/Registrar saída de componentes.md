# Caso de Uso: Registrar Saída de Componentes

## Atores
- Usuário PET (Bolsista/Almoxarife)
- Administrador

## Propósito
Registrar a retirada definitiva de itens (ex: quebrado, perdido) para manter o estoque real.

## Descrição
O usuário informa o motivo e a quantidade do item que está saindo do almoxarifado.

## Pré-condição
- O usuário deve estar autenticado.
- O item deve possuir saldo disponível.

## Pós-condição
O estoque do item é reduzido.

## Tipo
Primário e essencial.

## Referência
- RF004
- RF005

---

## Típica Sequência de Eventos

| Ação do Ator | Resposta do Sistema |
|-------------|--------------------|
| O usuário solicita o registro de saída de um componente. | O sistema apresenta formulário para informar motivo, quantidade e responsável. |
| O usuário preenche as informações necessárias. | O sistema verifica se a quantidade solicitada é menor ou igual ao saldo em estoque. |
| O usuário confirma a saída. | O sistema subtrai a quantidade do estoque total e confirma a operação. |