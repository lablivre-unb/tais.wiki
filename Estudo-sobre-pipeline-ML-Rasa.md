In traditional programming, the focus is on code. In machine learning projects, the focus shifts to representation. That is, one way developers hone a model is by adding and improving its features.


# Rasa NLU
Objetivo do RasaNLU - aplicar algoritmos de linguagem natural para extrair a intenção do usuários (__intent__) a partir do texto inserido por este.

**Input**: frase(s) digitadas pelo usuário

**Output**: intenção do usuário (__intent__) + a confiança dessa estimativa [0,1]

* Pipeline do NLU

* Hiperparâmetros


## Rasa Core

Objetivo: gestão do diálogo entre o usuário e o bot. A principal funcionalidade é o policy, que recebe a __intent__ do usuário, atualiza o __tracker()__ e prevê a melhor ação do bot (__utter__, __action__, __listening__)

**Input**: ultima __intent_ inserida pelo usuário

**Output**: próxima ação para o usuário (__utter__, __action__, __listening__)

* Pipeline do Core

* Policy

* Hiperparâmetros
- __BATCH_SIZE__
- __VALIDATION_SPLIT__
- __TRAINING_EPOCHS__
- __loss__
- __acc__
- __val_loss__
- __val_acc__
- __MAX_HISTORY__
- augmentation_factor

# [Boas práticas para criação de __intents__](https://github.com/lappis-unb/rouana/wiki/Intents-Eficientes)

# [Boas práticas para criação de __stories__](https://github.com/lappis-unb/rouana/wiki/Novo-Modelo-de-Di%C3%A1logos)

# Leitura Sugerida

## Basico ML
* Curso bem interessante de tensor flow/Machine Learning [https://developers.google.com/machine-learning/crash-course/](https://developers.google.com/machine-learning/crash-course/) - Vale a pena ler sobre classificação de textos que é a base do RasaNLU ([https://developers.google.com/machine-learning/guides/text-classification/step-2-5#figure-5](https://developers.google.com/machine-learning/guides/text-classification/step-2-5#figure-5))

* Bom para entender a relação entre os hiperparametros de uma rede neural - [https://playground.tensorflow.org](https://playground.tensorflow.org)


* Visualização de intents - [https://projector.tensorflow.org](https://projector.tensorflow.org)

* Tensorflow e chatbots - [https://chatbotsmagazine.com/contextual-chat-bots-with-tensorflow-4391749d0077](https://chatbotsmagazine.com/contextual-chat-bots-with-tensorflow-4391749d0077)

* Funcionamento do algoritmos do embedding do tensorflow, usado no RASANLU - [https://www.tensorflow.org/tutorials/representation/word2vec](https://www.tensorflow.org/tutorials/representation/word2vec)

* Funcionamento do algoritmo LSTM, base teórica do KerasPolicy - [http://adventuresinmachinelearning.com/keras-lstm-tutorial/](http://adventuresinmachinelearning.com/keras-lstm-tutorial/)
