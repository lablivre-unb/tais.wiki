# Relatório de Entrega Outubro a Dezembro 2018

[Issue 245](https://github.com/lappis-unb/tais/issues/245)

## Objetivos

O objetivo principal deste período foi a melhoria da inteligência da Tais e aumento do seu conhecimento.

1. Estudo das estruturas internas do Rasa
1. Teste de parâmetros do Rasa
1. Atualização do Rasa
1. Cadastro de novas perguntas e respostas
1. Melhoria das respostas já cadastradas
1. Ambiente de produção
1. Integração entre o Rasa e Rocketchat

## Funcionalidades

### Estudo das estruturas internas do Rasa

**Objetivo**

Para podermos melhorar nossa capacidade usar, alterar, e contribuir com o Rasa. Precisamos estudar suas estruturas internas e suas interfaces, para levantar algoritmos e parâmetros que possam ser modificados para o nosso contexto.

**Tarefas**

- Levantar possíveis algoritmos implementados no rasa
- Investigar quais cabem no nosso contexto
- Utilizar e testar os algoritmos alterando as estruturas de conversa necessárias

### Teste de parâmetros do Rasa

**Objetivo**

Cada algoritmos utilizado no rasa possui alguns parâmetros que podem melhorar ou piorar o treinamento. Para melhorar nosso entendimento sobre os algoritmos, precisamos levantar os parametros que devemos modificar, e utilizar um método de hyper-parametrização para testar várias combinações dos parâmetros.

**Tarefas**

- Levantar parâmetros dos algoritmos
- Testar diferentes parâmetros para identificar os que dão os melhores resultados

### Atualização do Rasa

**Objetivo**

A versão anterior que estavamos utilizando era a versão 10, porém o rasa evoluiu bastante para a versão 11, aposentando alguns algoritmos e estruturas e consertando vários bugs que estavamos tendo. Assim para termos acesso as atualizações, precisamos adaptar as estruturas antigas utilizadas.

**Tarefas**

- Atualizar o rasa para a versão 11
- Evolução do connector com o rocketchat
- Reestruturar os containers para comportar a atualização

### Cadastro de novas perguntas e respostas

**Objetivo**

Para expandir o conhecimento da Taís foi necessário levantar e priorizar novas perguntas e respostas que ela deveria responder, junto ao MinC.

**Tarefas**

- Levantamento dos conhecimentos pendentes da Taís
- Priorização dos conhecimentos
- Estruturação do conhecimento em perguntas e respotas
- Cadastro das perguntas e repostas
- Teste do novo conhecimento

### Melhoria das respostas já cadastradas

**Objetivo**

As respostas que já existiam, precisavam ser revistas para ficar mais assertivas e com melhor linguagem.

**Tarefas**

- Revisão dos textos escritos
- Melhoria das perguntas e textos de repostas

### Ambiente de produção

**Objetivo**

Para disponibilizar a Taís em produção para uso dos usuários. É necessário configurar o ambiente de produção para disponibilizar o chat no portal da lei rouanet.

**Tarefas**

- Configuração dos livechat na página inicial da lei rouanet

### Integração entre o Rasa e Rocketchat

**Objetivo**



**Tarefas**

- Desenvolvimento do tracker store para o elasticsearch
- Levantamento da stack do elasticsearch
- Configuração do elasticsearch
- Elaboração da vizualizações no kibana

## Documentos Gerados