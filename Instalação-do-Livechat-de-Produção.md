**Versão da Taís** 2.0.x

Para instalar o Livechat, cole o javascript a seguir antes da tag que encerra o `body`, `<\body>`.

```js
<!-- Start of Rocket.Chat Livechat Script -->
<script type="text/javascript">
(function(w, d, s, u) {
	w.RocketChat = function(c) { w.RocketChat._.push(c) }; w.RocketChat._ = []; w.RocketChat.url = u;
	var h = d.getElementsByTagName(s)[0], j = d.createElement(s);
	j.async = true; j.src = 'https://lappis.cultura.gov.br/packages/rocketchat_livechat/assets/rocketchat-livechat.min.js?_=201702160944';
	h.parentNode.insertBefore(j, h);
})(window, document, 'script', 'https://lappis.cultura.gov.br/livechat');
</script>
<!-- End of Rocket.Chat Livechat Script -->
```