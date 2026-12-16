# Roteiro de entrevista

**Demonstração de um minuto** — Abra Sincronização ERP e explique o estado Estável. Altere o campo para 100, 25 e mostre como a regra muda o resultado. Abra o último exemplo e explique por que ele merece atenção.

**Onde a IA entra?** Sugira uma verificação operacional sem assumir a causa das falhas. Essa é a instrução central do agente. A ferramenta oferece uma orientação por estado. A saída do modelo é um parecer sujeito a revisão. O código determina o resultado exibido.

**Como lidar com concorrência?** A reserva ignora linhas bloqueadas. Após 15 minutos uma execução lenta pode perder a reserva. O número da tentativa impede que ela sobrescreva um resultado mais recente. Isso não elimina chamadas duplicadas ao modelo.

**O que mediria antes da implantação?** Usaria casos rotulados, tempo por execução, taxa de pareceres incorretos e falhas de integração. Os quatro exemplos não demonstram retorno financeiro.

**Qual seria a melhoria prioritária?** Importar janelas agregadas da API do n8n, identificar eventos repetidos e registrar a recuperação de cada fluxo.
