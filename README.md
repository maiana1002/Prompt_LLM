# Sistema de Geração de Casos de Teste de Usabilidade

Aplicação desenvolvida como parte do Trabalho de Conclusão de Curso (TCC), com o objetivo de gerar casos de teste de usabilidade a partir de estórias de usuário, utilizando Grandes Modelos de Linguagem (LLMs).

A aplicação utiliza a API da OpenAI (GPT 5.6 Terra), combinando as técnicas de engenharia de prompt CoT (Chain of Thought) e PICCO, além de critérios de usabilidade fundamentados nas heurísticas de Nielsen e na norma ISO/IEC 25010:2023.

## 1. Pré-requisitos

- **Python 3.11 ou superior:** linguagem utilizada no desenvolvimento.
- **Chave de API da OpenAI:** necessária para realizar as solicitações ao modelo GPT 5.6 Terra.

### Bibliotecas e dependências

- FastAPI;
- Uvicorn;
- Pydantic;
- OpenAI.

## 2. Execução da aplicação

### Inicialização do servidor

```bash
uvicorn main:app --reload
```

O servidor será iniciado localmente, disponibilizando a API para receber as solicitações da interface.

### Acesso à interface

Após iniciar o servidor, acesse a interface web pelo navegador, utilizando o endereço configurado para a aplicação.

## 3. Utilização da aplicação

1. Acesse a interface web da aplicação.
2. Insira a estória de usuário no campo indicado, seguindo o formato:

   `Como [perfil], desejo [ação], para [benefício].`

3. Solicite a geração dos casos de teste.
4. A aplicação realiza a validação da estória informada.
5. Caso a estória seja válida, o conteúdo é encaminhado para processamento pelo modelo GPT 5.6 Terra.
6. Os casos de teste gerados são estruturados e validados.
7. O resultado é apresentado na interface para consulta.

## 4. Observações

- É necessário possuir uma chave de API válida da OpenAI.
- A geração dos casos de teste depende da disponibilidade da API externa.
- Estórias incompletas ou fora do formato esperado podem ser rejeitadas pela validação inicial.
- Os casos de testes gerados ficam salvos em: casos_gerados

## ➡ PROMPT
- O caminho para o prompt completo está em: App > Prompts > caso_teste_prompt.py
- O caminho para as estórias usadas durante a etapa experimental está em: App > Prompts > estorias_experimento


## embeddings/

Avaliação semântica entre os casos manuais e os casos gerados pela IA.

| Caminho | Descrição |
|---|---|
| `dados/Base_Embeddings_Casos_Teste.xlsx` | Planilha de entrada da avaliação, com as abas RESUMO, PASSOS e USABILIDADE. 
| `resultados/caso_a_caso/matriz_casos.csv` | Matriz 10×10 de similaridades entre casos manuais e casos gerados. |
| `resultados/caso_a_caso/resultado_caso_a_caso.xlsx` | Resultado da identificação (10 de 10) e das similaridades usadas na monografia. |
| `resultados/caso_a_caso/avaliacao_mesma_acao.xlsx` | Casos lado a lado com a classificação da ação principal (Sim, Parcialmente ou Não) e as observações. |
| `resultados/matrizes/` | Matrizes de similaridade par a par da abordagem anterior. |
| `resultados/Resultados_Embeddings.xlsx` | Comparações par a par da abordagem anterior. |
| `resultados/Validacao_Cega.xlsx` | Pares para classificação às cegas, da abordagem anterior. |
| `scripts/dados.py` | Lê e valida a planilha de entrada e organiza os casos por estória. |
| `scripts/caso_a_caso.py` | Script principal da avaliação da monografia: gera a matriz, a identificação e a planilha de classificação. |
| `scripts/similaridade.py` | Gera as matrizes par a par da abordagem anterior. |
