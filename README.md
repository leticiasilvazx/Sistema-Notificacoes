# Sistema de Notificações

## Sobre o projeto

Este projeto consiste no desenvolvimento de um Sistema de Notificações em Python, criado como atividade acadêmica da disciplina de Sistemas de Informação.

O sistema permite ao usuário escolher entre três tipos de notificação: E-mail, SMS e Push. Após selecionar a opção desejada, o usuário informa o destinatário e a mensagem que deseja enviar.

O projeto utiliza conceitos de Programação Orientada a Objetos (POO) e o padrão de projeto **Factory Method**, responsável por organizar e facilitar a criação dos diferentes tipos de notificadores.

## Funcionalidades

- Selecionar o tipo de notificação:
  - E-mail;
  - SMS;
  - Push.
- Informar o destinatário da notificação.
- Digitar a mensagem.
- Simular o envio da notificação.
- Exibir uma confirmação de envio no terminal.
- Identificar opções inválidas.

## Tecnologias utilizadas

- **Python 3:** linguagem utilizada no desenvolvimento.
- **Programação Orientada a Objetos (POO):** utilização de classes, herança e abstração.
- **Factory Method:** padrão de projeto criacional utilizado para criar os diferentes tipos de notificadores.

## Estrutura do projeto

O sistema é composto por oito classes:

| Classe | Responsabilidade |
|---|---|
| `Notificador` | Define a estrutura dos notificadores. |
| `EmailNotificador` | Realiza o envio simulado por e-mail. |
| `SMSNotificador` | Realiza o envio simulado por SMS. |
| `PushNotificador` | Realiza o envio simulado por Push. |
| `CriadorNotificacao` | Define o método de criação e o processo de envio. |
| `CriadorEmail` | Cria um notificador de e-mail. |
| `CriadorSMS` | Cria um notificador de SMS. |
| `CriadorPush` | Cria um notificador Push. |

## Padrão de projeto utilizado

### Factory Method (Criacional)

O padrão Factory Method foi utilizado para separar a criação dos objetos do processo de envio das notificações.

A classe abstrata `CriadorNotificacao` define o método `factory_method()`, enquanto as classes `CriadorEmail`, `CriadorSMS` e `CriadorPush` implementam esse método para criar seus respectivos notificadores.

Essa organização facilita a manutenção e permite adicionar novos tipos de notificações futuramente.

### Adapter (Estrutural)

O padrão Adapter também foi estudado e proposto como uma possível extensão futura do sistema.

Ele poderia ser utilizado para integrar serviços externos de envio de mensagens que possuam métodos diferentes dos utilizados pelo sistema. Esse padrão não foi implementado nesta versão do projeto.

## Como executar o projeto

1. Instale o Python 3 em seu computador.
2. Faça o download ou clone este repositório.
3. Abra a pasta do projeto no VS Code ou em outro editor.
4. Execute o arquivo Python pelo terminal:

```bash
python main.py
```

5. Escolha o tipo de notificação desejado.
6. Informe o destinatário e a mensagem.
7. Confira o resultado apresentado no terminal.

## Observação

O projeto realiza apenas uma simulação do envio de notificações. Não existe integração com servidores de e-mail, operadoras de SMS ou serviços reais de notificações Push.
