# Caso de Uso: Registrar Entrada de Componentes

## Atores
- Usuário PET (Bolsista/Almoxarife)
- Administrador

## Propósito
Registrar a chegada de novos itens no estoque para aumentar a disponibilidade.

## Descrição
O usuário informa os dados da carga recebida para que o sistema atualize o saldo atual do componente.

## Pré-condição
O usuário deve estar autenticado no sistema.

## Pós-condição
O estoque do item é atualizado automaticamente.

## Tipo
Primário e essencial.

## Referência
- RF003
- RF005
- RF006

---

## Típica Sequência de Eventos

| Ação do Ator | Resposta do Sistema |
|-------------|--------------------|
| O usuário acessa a opção de registrar entrada de componentes. | O sistema apresenta um formulário para seleção do item, quantidade, responsável e observações. |
| O usuário seleciona o componente e preenche os campos solicitados. | O sistema valida se os dados são numéricos e positivos. |
| O usuário confirma o registro. | O sistema atualiza o saldo total em estoque e registra o histórico da transação. |