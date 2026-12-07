# Desafio 02 — Notas de um cursinho

Análise dos dados fictícios de um cursinho preparatório. A base original tem 368 linhas e 360 alunos diferentes. A nota final é a do simulado, na escala de 0 a 100.

**Autora** — Carla Bianca Abreu Marinho

## Perguntas

1. Qual foi a nota média no simulado final em cada turno, manhã e noite?
2. Quem estudou mais horas por semana fora da aula tendeu a tirar notas maiores?
3. Houve diferença na nota média entre quem fez os simulados de treino e quem não fez?

## Principais conclusões

| Comparação | Alunos considerados | Conclusão |
|---|---:|---|
| Turnos | 354 | Os dois turnos tiveram médias próximas. A turma da manhã ficou com 56,88 pontos e a da noite com 56,36. |
| Horas de estudo | 332 | A correlação foi de 0,51. Isso mostra uma tendência moderada de aumento da nota conforme aumentam as horas de estudo. |
| Simulados de treino | 354 | Quem fez os simulados de treino teve média 59,36. No grupo que não fez, a média foi 53,89. |

Dos alunos com nota final, 178 fizeram os simulados de treino e 176 não fizeram. A diferença entre as médias, calculada antes do arredondamento, foi de 5,48 pontos. No teste t de Welch bilateral, o valor-p foi aproximadamente 0,00000446. Como ficou abaixo de 0,05, há evidência de diferença entre as médias.

## Arquivos

- [Notebook executado](desafio02_cursinho.ipynb) com o tratamento da base, os gráficos e o teste.
- [CSV original](dados/cursinho_notas.csv), fornecido no material do desafio.
- [CSV tratado](dados/cursinho_notas_tratado.csv), gerado pelo próprio notebook.
- [Funções de apoio](apoio.py) para desenhar os gráficos e calcular o teste de Welch.
- [Dependências](requirements.txt) para executar o projeto.

## Como executar

1. Extraia o ZIP e abra um terminal na pasta que contém este README.
2. Com Python 3.10 ou mais recente, rode `python -m pip install -r requirements.txt`.
3. Rode `python -m jupyter lab` e abra `desafio02_cursinho.ipynb`.
4. No menu **Kernel**, escolha **Restart Kernel and Run All Cells** (reiniciar e executar todas as células).

O notebook lê `dados/cursinho_notas.csv` por um caminho relativo. Mantenha a pasta `dados/` e `apoio.py` ao lado do notebook.

## Reflexão

**O que ficou mais fácil em Python do que em uma planilha?**

Separar os alunos por grupo e calcular as médias.

**Como o trabalho foi organizado?**

Fiz o trabalho individualmente.
