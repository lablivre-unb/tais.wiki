# Rasa NLU

Objetivo do RasaNLU - aplicar algoritmos de linguagem natural para extrair a intenção do usuários (__intent__) a partir do texto inserido por este.

**Input**: frase(s) digitadas pelo usuário

**Output**: intenção do usuário (__intent__) + a confiança dessa estimativa [0,1]

* Pipeline do NLU

* Hiperparâmetros



* Como fazer boas intents 


## Rasa Core

Objetivo: gestão do diálogo entre o usuário e o bot. A principal funcionalidade é o policy, que recebe a __intent__ do usuário, atualiza o __tracker()__ e prevê a melhor ação do bot (__utter__, __action__, __listening__)

**Input**: ultima __intent_ inserida pelo usuário

**Output**: próxima ação para o usuário (__utter__, __action__, __listening__)

* Pipeline do Core

* Policy

* Hiperparâmetros

