Estes passos devem ser realizados quando a Tais estiver em processo de manutenção ou fora do ar, devido à atualizaçõs ou erros.

#### Passos para configurar a página de manutenção na TAIS

- Entrar no django admin na rota '/admin'. **Ex:** tais.lappis.rocks/admin
- Caso já exista um objeto chamado 'Maintainance Period' não é preciso criar outro objeto. Pule o próximo passo.
- Criar um objeto do tipo `Maintainances`, indo em adicionar e depois em `salvar`.
- Edite o objeto criado indo em `Maintainances -> Maintainance Period`.
- Dentro da página de edição do objeto basta `marcar/desmarcar` o atributo 'Set maintainance page' para `ativar/desativar` a página de manutenção.
- Para verificar se a página de manutenção está ativa volte para a url raiz do django: https://tais.lappis.rocks

**OBS: É preciso criar apenas um objeto do tipo Maintainance. E utilizar o atributo deste objeto para ativar o aviso de manutenção quando necessário.**

