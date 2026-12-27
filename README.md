# n8n Watchtower

**Indicadores de falhas em automações**

Compare a taxa de falhas com os limites de atenção (5%) e criticidade (20%).

[Vídeo de 36 segundos](docs/Demo.mp4) · [Painel offline](Painel.html) · [Implantação](docs/Implantacao.md)

## Experimento sem credenciais

Baixe o projeto, abra Painel.html e no primeiro exemplo digite **100, 25**. Clique em Simular e confira o estado **Crítico**. Compare os outros casos e restaure os exemplos. O vídeo reúne seis capturas do teste no navegador.

Importe [Demo.json](workflows/Demo.json) no n8n e execute manualmente para processar os quatro casos originais. O painel usa as mesmas regras localmente. As edições ficam no navegador até recarregar a página.

## Decisões e limites

O primeiro número representa as execuções da janela e o segundo, as falhas. Com 100 execuções e 25 erros o alerta é crítico. Sem execuções, o painel exibe Sem dados. A fila recebe contagens estruturadas de exemplo. O projeto não coleta métricas de outra instância do n8n nem dispara alertas externos.

## Arquitetura avançada

```mermaid
flowchart TD
 T[Agenda ou teste manual] --> B[Reservar caso no PostgreSQL]
 B --> C[Analisar dados]
 C --> A[Agente de operações]
 A <--> M[Ollama]
 A <--> H[Memória por caso]
 A <--> F[Consultar guia]
 A --> V[Validar parecer]
 V --> D[Gravar para revisão]
```

![Editor n8n com o fluxo importado](docs/Fluxo.png)

O [fluxo avançado](workflows/Avancado.json) recebe casos estruturados na fila PostgreSQL. A agenda processa até um registro a cada cinco minutos quando publicada. O código preserva o resultado calculado, mesmo que o modelo sugira outro. A validação de formato não garante precisão do [parecer](prompts/agente.txt). A entrada SQL pressupõe dados no formato dos exemplos, sem informações pessoais.

## Testes

Na raiz do projeto, com Node.js e Python em ambiente isolado, execute os comandos abaixo.

```sh
node tests/test.cjs
python -m pip install playwright
python -m playwright install chromium
python tests/painel.py
```

Foram verificados os quatro estados esperados, a equivalência entre códigos de análise, o tratamento de respostas inválidas, as interações no Chromium e a importação visual no editor. Os avisos de credencial são esperados. Ainda falta executar o conjunto Docker, PostgreSQL, Ollama, memória e agenda.

## Ambiente leve para testes

O arquivo opcional requer Docker Compose 2.24.4 ou superior. Para abrir o editor local com PostgreSQL sem iniciar o Ollama, prepare o `.env` conforme o guia de instalação. Use um projeto por vez em máquinas com pouca memória.

```sh
docker compose -f docker-compose.yml -f compose.leve.yaml config --services
docker compose -f docker-compose.yml -f compose.leve.yaml up -d
```

Repita os dois parâmetros `-f` ao gerenciar esse ambiente. O modo leve não desliga contêineres já ativos e não substitui o modelo por uma API. Mantenha as automações que exigem IA local desativadas. O procedimento completo do guia continua disponível para quem usa o modelo local.
