\# Coletor de Dados de Esquemas (YSQ) em Python



\## Sobre o Projeto

Este repositório contém um script Python focado na coleta estruturada de dados através de interface de linha de comando (CLI). O programa automatiza a aplicação do Questionário de Esquemas de Young (YSQ-S3), abstraindo cálculos complexos em laços de repetição lógicos e garantindo a persistência dos dados brutos e métricas calculadas em um arquivo analítico estruturado (.csv).



\## Diferenciais Técnicos (Abordagem Data Engineering)

\* \*\*Design Orientado a Dados (DRY):\*\* Substituição de rotinas de variáveis repetitivas e codificadas rigidamente (hardcoded) por matrizes e dicionários, aplicando o princípio de não-repetição.

\* \*\*Agrupamento Algorítmico:\*\* Utilização de indexação por padrão matemático (`range(start, stop, step)`) para correlacionar 90 variáveis isoladas em 18 dimensões analíticas em tempo de execução.

\* \*\*Tratamento de Exceções:\*\* Implementação de mecanismos `try/except` validando os dados na origem (garantindo que tipos numéricos fora da escala ou literais sejam rejeitados preventivamente).

\* \*\*Processo ETL Básico:\*\* O script extrai a resposta do usuário, transforma as matrizes calculando médias ponderadas de grupos, e carrega os resultados finais acrescentando-os (append mode) automaticamente a um banco de dados local `.csv`.



\## Como Executar

1\. Certifique-se de ter o Python 3.x instalado.

2\. Clone o repositório e execute no terminal:

bash

python coletor\_ysq\_etl.py

