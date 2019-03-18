# Estudo de Ferramentas de Gerenciamento de Conteudo

Este documento contém um estudo sobre ferramentas capazes de gerenciar o 
conteúdo de um **chatbot**. 

O objetivo principal deste estudo é econtrar **ferramentas, frameworks,**
**softwares ou scripts** que permitam o gerenciamento do coteúdo (`intents`,
`utters` e `stories`) de forma que pessoas não técnicas consigam gerenciar
e evolui-lo, possivelmente por meio de uma aplicação web.

## Tabela de comparação

Tabela referente ao estudo de ferramentas de apoio a construção de um
gerenciador de **inserção, edição e remoção** de conteúdo.

| Nome da Ferramenta  |  Pago? (Sim/Não) | OpenSource? (Sim/Não)| Quant. Star  | Quant. Fork  | Quant. Issue | Quant. PR | Adiciona Conteúdo? (Sim/Não) | Remove Conteúdo? (Sim/não) | Edita Conteúdo? (Sim/Não) | Data da última atualização | Linguagem |
|:---------------------------------------------------:|:---:|:---:|:------:|:---:|:---:|:--:|:----:|:----:|:----:|:-----------:|---------------|
|[Xenioo](https://www.xenioo.com/en/)                 | Sim | Sim | 0      | 0   | 0   | 0  | Sim  | Sim  | Sim  | 03/10/2018  | HTML / C#     |
|[BotPress](https://botpress.io/)                     | Não | Sim | 6.978  | 695 | 70  | 10 |      |      |      | 10/03/2019  | javascript    |
|[Articulate](https://github.com/samtecspg/articulate)| Não | Sim | 250    | 67  | 68  | 0  |      |      |      | 14/03/2019  | React Native  |
|[Flow.ai](https://flow.ai/)                          |||||||||||||

## Descrição das ferramentas

Após o uso de cada uma das ferramentas segue a descrição do uso e impressões
de cada uma delas.

### Xenioo

### BotPress

Botpress é uma ferramenta completa para o **desenvolvimento** de `chatbots`
permite o uso do `rasa-nlu` para identificação das `intents` mas não permite
a utilização do `rasa-core`. Esta ferramenta também não permite a importação
de arquivos como `domain.yml`.

### Articulate

Articulate é uma plataforma bem completa no gerenciamento de `chatbots`.
Possui uma interface bonita e utiliza o `rasa-nlu` e `rasa-core` "por dentro",
outro ponto interessante desta ferramenta é a importação e exportação de um 
arquivo `json` com todo o bot.

Esta plataforma é divida principalmente em **API** e **UI**, onde é necessário
programar todas interações. A principal tecnologia utilizada é o `javascript`
e no *frontend* o `reactnative`.

O projeto é todo `dockerizado` e possui integrações com `elasticsearch`, porém
quando é executado toda a `stack` utiliza bastante recursos computacionais.

A interface é muito boa para criação de um `chatbot` nela porém não é voltada
para importação e gerenciamento de um `chatbot` pronto, então grandes mudanças
são necessárias na interface e também na `api`. O entendimento do uso do
`elasticsearh` e adapatação pro contexto também é importante.

### Flow.ai