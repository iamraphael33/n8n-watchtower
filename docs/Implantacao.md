# Laboratório local

1. Instale Docker com Compose. Copie .env.example para .env e preencha cada campo com um segredo distinto gerado por `openssl rand -hex 32`. Guarde a chave de criptografia para recuperar as credenciais do editor.
2. Rode `docker compose config --quiet && docker compose up -d`. O arquivo database/01.sql cria a fila com quatro casos na primeira inicialização de um volume vazio. Use uma base exclusiva para o projeto.
3. Execute `docker compose exec ollama ollama pull qwen2.5:7b`. Para trocar o modelo, baixe outro com suporte a ferramentas e ajuste Modelo local no editor. Dimensione memória e disco conforme o modelo.
4. Abra http://127.0.0.1:5690 e configure a conta local. Importe workflows/Avancado.json. Configure Postgres no host postgres, porta 5432, usuário e banco lab1, senha do .env, SSL desativado apenas na rede interna do laboratório. Vincule a credencial a todos os nós SQL e à memória. Configure Ollama com http://ollama:11434 em Modelo local.
5. Rode Teste manual e confira a chamada a consultar_guia. O prompt em prompts/agente.txt está incorporado no agente. Ao editar o arquivo, atualize também a mensagem de sistema no n8n.
6. Consulte os resultados com o comando abaixo. Para demo-00 espere estado revisao, status Estável. Verifique o valor e o parecer. Repita com demo-01 e confirme que a memória não misturou os registros.

```sh
docker compose exec postgres psql -U lab1 -d lab1 -c 'SELECT id,estado,reserva,tentativas,resultado FROM fila ORDER BY id'
```

Publique o fluxo no editor somente após o teste manual. Cada disparo a cada cinco minutos tenta reservar um caso. A fila vazia interrompe o processamento. A máquina e os serviços precisam permanecer ativos.

## Falhas a simular

- Execute duas vezes em paralelo e confira IDs distintos. A reserva usa FOR UPDATE SKIP LOCKED. Uma execução com mais de 15 minutos pode perder a reserva. A gravação confere o número da tentativa para descartar respostas antigas.
- Desligue Ollama no laboratório. O agente tenta duas vezes. Se a execução parar antes da gravação, a reserva expira em 15 minutos. Investigue pendentes com três tentativas, que deixam de entrar na seleção. Confira `docker compose logs ollama` e restabeleça o serviço.
- Para recuperar um registro, pause a agenda e aguarde o fim das execuções. Após conferir o histórico, execute no psql para o ID afetado `UPDATE fila SET tentativas=0,reserva=NULL WHERE id='demo-00' AND estado='pendente' AND tentativas=3 AND reserva<now();`. A memória anterior permanece.
- JSON inválido recebido pelo validador gera uma marca de erro para revisão. Verifique o modelo e a mensagem de sistema antes de tentar novamente.

Para encerrar, despublique o fluxo e execute `docker compose down`. Preserve volumes e chave. Antes de uso compartilhado, restrinja os privilégios SQL, fixe a imagem do Ollama, defina retenção e valide restauração de backups.


## Critério de aceite

Na ordem demo-00 a demo-03, confira os estados Estável, Atenção, Crítico, Sem dados. Confira se o parecer respeita os valores. Não aprove saídas com erro. Para repetir o experimento, insira novos identificadores em uma base de testes. Reiniciar o Compose com o mesmo volume preserva os dados.
