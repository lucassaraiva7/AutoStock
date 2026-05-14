# Caso de Uso: Devolver Item

## Atores
- Usuário PET (Bolsista/Almoxarife)
- Administrador

## Propósito
Registrar a devolução de um componente emprestado, retornando-o ao estoque disponível.

## Descrição
O usuário localiza o empréstimo ativo e o marca como devolvido, para que o sistema atualize automaticamente a quantidade em estoque do componente.

## Pré-condição
- O usuário deve estar autenticado no sistema.
- Deve existir ao menos um empréstimo ativo registrado para o componente.

## Pós-condição
- O empréstimo é marcado como devolvido.
- O estoque do componente é atualizado automaticamente com a quantidade devolvida.

## Tipo
Primário e essencial.

## Referência
- RF005
- RF007
- RF008

---

## Típica Sequência de Eventos

| Ação do Ator | Resposta do Sistema |
|-------------|--------------------|
| O usuário acessa a opção de gerenciar empréstimos. | O sistema exibe a lista de empréstimos ativos. |
| O usuário localiza e seleciona o empréstimo a ser devolvido. | O sistema exibe os detalhes do empréstimo: componente, quantidade, responsável e data de saída. |
| O usuário confirma a devolução do item. | O sistema valida se o empréstimo ainda está ativo e não foi devolvido anteriormente. |
| — | O sistema marca o empréstimo como devolvido, registra a data de devolução e atualiza o saldo em estoque do componente. |

---

## Sequências Alternativas

### A1 — Empréstimo já devolvido
Caso o empréstimo selecionado já tenha sido marcado como devolvido, o sistema exibe uma mensagem de erro informando que o item já foi devolvido e não realiza nenhuma alteração.

### A2 — Empréstimo não encontrado
Caso não existam empréstimos ativos, o sistema exibe uma mensagem informando que não há empréstimos pendentes de devolução.