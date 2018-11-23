# Atualização de conteúdo do bot

Para atualizar o [conteúdo atual](https://github.com/lappis-unb/rouana/wiki/Mensagens-da-Ta%C3%ADs) da Taís, é nessário:

* Clonar a wiki no seu computador (o comando abaixo vai clonar a wiki em uma pasta de nome `wiki`):

`git clone https://github.com/lappis-unb/rouana.wiki wiki`

* Clone o repositório da Taís no seu local:

`git clone https://github.com/lappis-unb/rouana.wiki`

* Execute o script na pasta `scripts` dentro da `wiki`:

`python wiki/scripts/messages.py -bp 'rouana/' -mp 'wiki/Mensagens-da-Taís.md'`

* Adicione e commite a atualização no arquivo `Mensagens-da-Taís.md`:

`git add Mensagens-da-Taís.md`

`git commit -sm "Atualização do conteúdo da Taís"`

* Faça o push das atualizações:

`git push origin master`
