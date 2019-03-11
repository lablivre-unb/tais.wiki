### Estudo de "Evaluating and Testing" do Rasa

* Foi utilizado como ferramenta de estudo a wiki disponibilizado pelo Rasa (https://rasa.com/docs/core/evaluation/#evaluation), no qual se teve conhecimento da utilidade e de como deve ser ministrado.
* O documento em si, relata as formas disponíveis que a plataforma nos oferece de avaliação, onde avalia um modelo já treinado com o conjunto de histórias de teste, e no outro usa em conjunto o RASA NLU para analisar as mensagens de intenção. Sendo nossas exigências o caráter de avaliação do fluxo com relação as intenções, escolheu-se a segunda  opção, onde se pré define mensagens no formato no formato do usuário e correlacionando-os com as utters de acordo com as intenções.

![image](https://user-images.githubusercontent.com/38738836/53493800-0291aa80-3a7b-11e9-82d6-1ba0f6530747.png)


### Estruturação do arquivo de analise

* Sabe-se que o teste do Rasa nos possibilita avaliar o fluxo de ponta a ponta, com as intenções pré definidas pelo mesmo, desta forma, ele nos disponibiliza uma forma de visualização desse teste no qual ele nos fornece:
  
  * "precision" - quantidade de utter esperada dividida pela quantidade de utter ocorrida
  * "recall" - porcentagem de respostas que corresponderam a utter esperada.
  * "f1-score" - a porcentagem de relação da precisão com o recall, sendo (2x precisão x recall) / (precisão + recall)
  * "support" - o tanto de vezes que teste utiliza o componente.

![image](https://user-images.githubusercontent.com/38738836/53496480-e1cc5380-3a80-11e9-85e0-24fd4dd344b8.png)

#### Matriz:

  * Desses dados gera uma matriz pelo script que permite visualizar a distribuição de confiança para todas as previsões

  * Essa matriz nos permite visualizar a relação entre as utters esperadas (criadas pelos testes) e as utters ocorridas, priorizando o fluxo em que a conversa seguem e a intenções que as correspondem. Forma-se uma matriz quadrada onde sua coluna 0 e linha 0 são respectivamente, a quantidade de utters esperadas que correlacionaram com as utters ocorridas + as utters esperadas que não resultaram em nenhum valor e a action_list (o numero de intenções no teste).  
  * Há apenas uma exceção nesse quesito, quando houver um texto que retorne o fallback, ele criará uma matriz onde a coluna 0 e linha 0 são respectivamente, fallback e NONE o que fará a utter esperada cair no fallback.
