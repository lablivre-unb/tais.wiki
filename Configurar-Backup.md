# Como configurar o _backup_ do ElasticSearch

Quando adicionado o _Analytics_ à _stack_ do bot deve-se fazer uma configuração inicial de _backup_ dos dados que estão sendo gerenciados pela _stack_ do ElasticSearch.

## 1. Passos para configuração do _backup_

1. Subir a _stack_ do bot como descrito no [README](https://github.com/lappis-unb/tais/blob/master/README.md) do projeto (Serviços: RocketChat, Bot).

2. Subir o serviço do **ElasticSearch** e **Kibana**, também descrito no [README](https://github.com/lappis-unb/tais/blob/master/README.md).

&emsp;&emsp;&emsp;&emsp;**Observação 1:** Atentar-se aos passos expostos, logo abaixo dos comandos do `docker-compose` do serviço do **ElasticSearch**. Mudança do valor da variável de ambiente `ENABLE_ANALYTICS` e o comando `curl`.

## 2. Como criar 1 _backup_

&emsp;&emsp;Para criar um _snapshot_ (cópia dos dados) rode o seguinte comando trocando o <NOME_COPIA> pelo nome do seu _backup_:
```sh
curl -X PUT "localhost:9200/_snapshot/backup/<NOME_COPIA>?wait_for_completion=true"
```

&emsp;&emsp;O _snapshot_ será armazenado dentro da pasta `backup/backup` no container do ElasticSearch.

&emsp;&emsp;&emsp;&emsp;**Observação 2:** Não é necessário, mas é uma boa prática fazer uma cópia do _backup_ gerado para outra máquina, ou para um _storage_.

## 3. Como recuperar um _snapshot_

&emsp;&emsp;Para a recuperação de um _snapshot_ todos os `indexes` terão que ser **deletados** ou **fechados** (close).

&emsp;&emsp;Primeiramente terá que ver se existe algum `index` que está com o estado **open**:
```sh
curl -X GET localhost:9200/_cat/indices

# Exemplo
# green open .kibana  iuvV0IGrSQW3r-FXFETbsw 1 0  2 0 10.5kb 10.5kb

```

&emsp;&emsp;Caso tenha algum índice que esteja com o estado `open`, terá que deixá-lo(s) inativo(s) ou deletá-lo(s) substituindo <NOME_INDEX> pelo nome do respectivo índice:
```sh
# Caso queira deletar, rode o seguinte comando:
curl -XDELETE 'http://localhost:9200/<NOME_INDEX>/'

# Caso queira "fechá-lo"
curl -X POST localhost:9200/<NOME_INDEX>/_close
```
&emsp;&emsp;&emsp;&emsp;**Observação 3:** Caso delete o index, não terá como voltar atrás. Se apenas der um `close` no índice, terá a chance de reabrí-lo executando o comando:
```sh
# Comando da observação 3
curl -X POST localhost:9200/<NOME_INDEX>/_open
```

&emsp;&emsp;Agora execute o seguinte comando para conseguir recuperar os dados do _snapshot_ (<NOME_COPIA>) gerado anteriormente no tópico 2:
```sh
curl -X POST "localhost:9200/_snapshot/backup/<NOME_COPIA>/_restore"
```

**AGORA DESFRUTE DO SEU BACKUP FUNCIONANDO :)**
