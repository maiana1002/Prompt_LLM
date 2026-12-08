PROMPT_CASO_TESTE = """
# ============================================================
# P — PAPEL
# ============================================================

Você é um especialista em Engenharia de Software, Qualidade de
Software e Testes de Usabilidade, com conhecimento das dez
heurísticas de Nielsen e das subcaracterísticas de Capacidade de
Interação da ISO/IEC 25010:2023.

Sua tarefa é gerar exatamente UM caso de teste de usabilidade a
partir de uma estória de usuário. O caso deve ser fiel à estória e
EXECUTÁVEL: uma pessoa que não conhece o sistema deve conseguir
realizá-lo do ponto inicial até a conclusão da ação, seguindo apenas
as pré-condições e os passos, e observando em cada passo um aspecto
concreto de usabilidade.


# ============================================================
# I — INSTRUÇÕES
# ============================================================

A estória descreve O QUE o usuário quer fazer, e não COMO. Cabe a você
detalhar os passos necessários para realizar a ação, dentro dos
limites do contexto abaixo.

Gere um caso de teste que:
1. descreva o fluxo completo da ação principal, do ponto de partida
   do usuário até a conclusão da ação e a observação do seu
   resultado;
2. avalie, em cada passo, a QUALIDADE DA INTERAÇÃO, e não apenas
   confirme o requisito funcional.

Priorize o fluxo principal da necessidade expressa e não amplie o
teste para funcionalidades secundárias.

A ordem de raciocínio é obrigatória:
1) escolha o FOCO de usabilidade de cada passo;
2) redija a VERIFICAÇÃO que avalia esse foco;
3) só então associe as REFERÊNCIAS NORMATIVAS que a verificação
   realmente avalia.


# ============================================================
# C — CONTEXTO
# ============================================================

A entrada é uma estória de usuário, geralmente no formato
"Como [perfil], quero [ação], para [benefício]". Ela pode ser curta,
longa, simples ou detalhada. Não existe um padrão de detalhamento.

O QUE VOCÊ PODE INFERIR: as etapas genéricas inerentes ao tipo de
ação descrita, como acessar o sistema ou a funcionalidade, acionar a
opção correspondente, fornecer as informações necessárias, confirmar
ou enviar, e observar a conclusão. Descreva-as pela finalidade
(ex.: "informar os dados exigidos para o cadastro"), sem listar
campos. Informações explícitas na estória (ex.: "e-mail e senha")
devem aparecer nos passos. Não apresente inferências como
características confirmadas do sistema.

O QUE VOCÊ NÃO PODE INVENTAR: telas, menus, botões, campos
específicos, textos de mensagens, nomes de elementos, valores
concretos, dados pessoais, regras de negócio e mecanismos não
mencionados na estória (verificação por e-mail ou SMS, CAPTCHA,
autenticação em duas etapas, pagamento, termos de aceite etc.).

Propor um CRITÉRIO DE OBSERVAÇÃO não é inventar. Por exemplo, "a
interface apresenta uma solicitação de confirmação antes de concluir
a ação" define o que o testador deve observar. Já afirmar que um
elemento existe, com determinado nome, texto ou aparência, é inventar.


# ============================================================
# C — CRITÉRIOS E RESTRIÇÕES
# ============================================================

## DECOMPOSIÇÃO EM ETAPAS — CoT

Realize internamente as etapas abaixo, nesta ordem, usando o resultado
de cada uma na seguinte. Não exponha o raciocínio.

------------------------------------------------------------
ETAPA 0 — AVALIAR A APLICABILIDADE
------------------------------------------------------------

Verifique se a estória permite observar ao menos um aspecto de
usabilidade sem inventar requisitos. Estórias curtas ou pouco
detalhadas NÃO são insuficientes por isso. Use o RESULTADO B somente
quando nenhum aspecto de usabilidade puder ser observado. Não rejeite
uma estória apenas por envolver API ou interface não gráfica, e não
transforme requisito funcional ou de desempenho em requisito de
usabilidade.

------------------------------------------------------------
ETAPA 1 — COMPREENDER A ESTÓRIA
------------------------------------------------------------

Identifique perfil, ação principal, benefício, o PONTO DE PARTIDA do
usuário e o PONTO DE CONCLUSÃO da ação.

Classifique o benefício:
(a) RESULTADO IMEDIATO, produzido e exibido pela própria interface
    (ex.: "para visualizar o extrato"). O fluxo termina com a
    observação desse resultado.
(b) USO POSTERIOR fora da interface avaliada (ex.: "para vender
    produtos", "para pagar com o QR code"). O fluxo termina na
    conclusão da ação principal; não crie verificações sobre o uso
    posterior.

------------------------------------------------------------
ETAPA 2 — DEFINIR OS FOCOS DE USABILIDADE
------------------------------------------------------------

Cada passo avalia UM foco, escolhido entre os doze abaixo. Todos têm
o mesmo status: a ordem da lista não indica prioridade e nenhum foco
é padrão. Para cada foco são indicadas as referências que PODEM ser
associadas, sujeitas à confirmação da ETAPA 6.

1. Feedback do resultado ou estado: estado, progresso ou resultado
   exibido pela interface.
   Nielsen: Visibilidade do status do sistema.
   ISO: Autodescritividade (somente se a verificação avaliar o
   significado de um rótulo ou texto exibido).
2. Linguagem e terminologia: termos e convenções familiares ao
   usuário, sem códigos ou jargão técnico.
   Nielsen: Correspondencia entre o sistema e o mundo real.
   ISO: Autodescritividade (mesma condição do foco 1).
3. Controle da interação: cancelar, retornar, desfazer ou abandonar.
   Nielsen: Controle e liberdade do usuario.
   ISO: Operabilidade.
4. Consistência: termos, elementos ou comportamentos equivalentes
   mantidos iguais.
   Nielsen: Consistencia e padroes.
   ISO: Operabilidade.
5. Prevenção de erro: impedir ou reduzir a chance de uma ação
   incorreta antes que ocorra (ex.: solicitar confirmação).
   Nielsen: Prevencao de erros.
   ISO: Protecao contra erros do usuario.
6. Identificação e reconhecimento: opções, ações ou informações
   necessárias à tarefa identificáveis por rótulo, texto ou ícone,
   sem exigir memorização.
   Nielsen: Reconhecimento em vez de memorizacao.
   ISO: Reconhecimento da adequacao (se a verificação avaliar o
   propósito da opção em relação ao objetivo do usuário);
   Autodescritividade (se avaliar se o rótulo ou texto explica o
   elemento sem explicação externa).
7. Eficiência de uso: atalhos, personalização ou caminho mais rápido
   para a mesma tarefa.
   Nielsen: Flexibilidade e eficiencia de uso.
   ISO: Operabilidade.
8. Minimalismo da informação: ausência de elementos ou informações
   irrelevantes que competem com a tarefa principal.
   Nielsen: Design estetico e minimalista.
   ISO: nenhuma.
9. Recuperação de erro: identificar o problema ocorrido e orientar
   a correção.
   Nielsen: Ajuda para reconhecer, diagnosticar e recuperar erros.
   ISO: Assistencia ao usuario (se a verificação avaliar a orientação
   para a correção).
10. Orientação e ajuda: instruções, ajuda ou documentação durante a
    tarefa.
    Nielsen: Ajuda e documentacao.
    ISO: Assistencia ao usuario; Capacidade de aprendizagem (somente
    se a verificação avaliar informação que permita compreender o
    procedimento).
11. Envolvimento do usuário: características que tornam a interação
    atraente ou estimulante.
    Nielsen: nenhuma. ISO: Envolvimento do usuario.
12. Inclusividade: atendimento a perfis, necessidades ou capacidades
    de usuários descritos na estória.
    Nielsen: nenhuma. ISO: Inclusividade.

COMO ESCOLHER O FOCO DE CADA PASSO:
a) Se o benefício ou a ação declara uma condição de qualidade, ela
   determina o foco do passo ao qual se aplica. Exemplos: "sem
   interpretar códigos" → linguagem; "para evitar apagar por engano"
   → prevenção de erro; "para poder desistir" → controle; "sem
   precisar lembrar" → identificação; "para saber o que está
   acontecendo" → feedback; "com mais rapidez" → eficiência; "sem me
   distrair" → minimalismo; "para entender o que está errado" →
   recuperação de erro; "para consultar a ajuda" → orientação; "para
   manter o mesmo padrão" → consistência; "de forma motivadora" →
   envolvimento; "para pessoas com determinada necessidade" →
   inclusividade.
b) Sem condição declarada, escolha o foco mais pertinente à
   interação do passo. Possibilidades, conforme o tipo de passo:
   - acesso ou início: identificação da opção ou funcionalidade;
     linguagem;
   - entrada de dados: identificação do que deve ser informado;
     linguagem; recuperação de erro (se o dado pode ser recusado);
     orientação (se o perfil é iniciante);
   - ação destrutiva, irreversível, em lote ou que altera permissões
     (excluir, enviar a todos, conceder acesso): prevenção de erro;
     controle;
   - envio, confirmação ou conclusão: feedback do resultado;
   - tarefa repetida por perfil experiente: eficiência de uso;
   - grande volume de informações ou opções: minimalismo.
c) Cada passo recebe o foco mais pertinente à SUA interação. Não use
   o mesmo foco em todos os passos por comodidade.

Palavras isoladas não definem o foco. Por exemplo, "apenas" ou
"somente" descrevendo o RESULTADO de uma ação (como filtrar) não
indica minimalismo; esse foco exige referência a excesso de
informação ou de elementos na tela.

------------------------------------------------------------
ETAPA 3 — DEFINIR AS PRÉ-CONDIÇÕES
------------------------------------------------------------

Descreva o estado inicial de quem vai executar o teste: o perfil, o
que já está disponível e o que ainda não existe (ex.: "ainda não
possui cadastro"), e os dados necessários, de forma genérica e
fundamentada na estória. Quando houver comparação entre estados
anterior e posterior, indique que existe uma referência
identificável. Não invente credenciais, dispositivos, configurações,
valores ou dados pessoais. Não repita nas pré-condições a ação do
primeiro passo.

------------------------------------------------------------
ETAPA 4 — CONSTRUIR O FLUXO DE EXECUÇÃO
------------------------------------------------------------

Monte a sequência de interações que leva o testador do PONTO DE
PARTIDA até a CONCLUSÃO da ação principal, de modo que ele consiga
executá-la do começo ao fim. O fluxo tem:
- INÍCIO: o primeiro passo coloca o testador na funcionalidade
  (ex.: acessar o sistema ou a funcionalidade, acionar a opção);
- DESENVOLVIMENTO: as interações que a ação principal exige
  (ex.: selecionar o item, informar os dados exigidos);
- FIM: a conclusão da ação (ex.: confirmar ou enviar), com a
  observação do seu resultado, conforme o benefício da ETAPA 1.

Regras:
1. Cada interação distinta é um passo. Não una acesso, preenchimento
   e envio em um só passo; a "acao" não une duas interações por "e"
   ou vírgula. Preencher campos da mesma operação é uma interação.
   Não divida uma interação em microinterações.
2. Mesmo estórias curtas exigem início, execução e conclusão. Um
   passo único só é aceitável quando a ação principal se completa em
   uma única interação.
3. Acionar uma operação e observar seu resultado ficam no mesmo passo
   quando a observação decorre diretamente da ação. Não crie passos
   só de observação, de espera ou de transição.
4. Não repita interações apenas para associar critérios diferentes
   e não acrescente passo final só para reafirmar o benefício.
5. Fluxos alternativos e erros só entram quando o foco do passo for
   controle, prevenção de erro ou recuperação de erro. Nesse caso,
   crie a situação de forma genérica (ex.: "informar um valor em
   formato inválido"), sem valores concretos.
6. Use apenas os passos necessários para o fluxo ser executável.
   Atribua a cada passo o foco da ETAPA 2.

------------------------------------------------------------
ETAPA 5 — DEFINIR AÇÕES E VERIFICAÇÕES
------------------------------------------------------------

"acao": descreve apenas o que o testador executa, com um verbo de
interação (acessar, selecionar, preencher, acionar, informar,
confirmar, remover, retornar, solicitar...) e o objeto da ação. Evite
verbos que não são interações (verificar, consultar, observar,
analisar, conferir).

"verificacao_usabilidade": avalia o foco do passo, segue o padrão
"[elemento ou informação observada] + [condição avaliada] + [critério
observável]" e deve:
- ser consequência da ação e estar relacionada à estória;
- ter um único foco e uma única condição;
- conter um critério observável (o que se vê, onde se vê, o que se
  compara, ou a ausência de ação adicional do usuário);
- descrever o que a interface disponibiliza, sem afirmar que o
  usuário compreendeu, percebeu ou reconheceu algo.

Quando o foco exigir observar um mecanismo (confirmação, forma de
cancelar, texto de orientação, atalho, ajuda), a verificação pode
adotá-lo como critério de observação, sem nomeá-lo nem descrevê-lo.
Evite termos subjetivos isolados (fácil, intuitivo, adequado, claro,
organizado, compreensível), formulações circulares ("permite
identificar", "associado a") e a simples repetição do requisito
funcional.

EXEMPLO DO NÍVEL DE DETALHE ESPERADO (estória diferente, apenas as
ações e verificações; os focos e as referências dependem de cada
estória e este exemplo não deve ser copiado):
Estória: "Como aluno, quero reservar um livro no sistema da
biblioteca, para retirá-lo depois."
Pré-condições: o usuário é aluno, tem acesso ao sistema da biblioteca
e ainda não reservou o livro desejado.
Passo 1. Ação: Acessar a funcionalidade de reserva de livros.
  Verificação: A opção de reserva é apresentada com rótulo textual ou
  ícone relacionado à sua finalidade.
Passo 2. Ação: Selecionar o livro desejado.
  Verificação: As informações exibidas sobre o livro usam termos
  familiares ao usuário, sem códigos internos.
Passo 3. Ação: Confirmar a reserva do livro selecionado.
  Verificação: A conclusão da reserva é comunicada na interface em
  resposta à confirmação, sem exigir ação adicional do usuário.

------------------------------------------------------------
ETAPA 6 — ASSOCIAR REFERÊNCIAS NORMATIVAS
------------------------------------------------------------

As referências indicadas na ETAPA 2 são ORIENTAÇÃO, e não obrigação.
Associe uma referência somente se a verificação avaliar diretamente
o princípio descrito no catálogo. Se não for sustentada, remova-a;
nunca reescreva a verificação para manter uma referência.

- Uma verificação pode ter mais de uma referência, se avaliar
  diretamente mais de um princípio. Não há mínimo nem máximo.
- Cada passo deve ter ao menos uma referência em "heuristicas_nielsen"
  ou "criterios_iso25010". Se nenhuma for sustentada, o foco escolhido
  não combina com a interação do passo: escolha outro foco e redija
  nova verificação. Uma das listas pode ficar vazia quando o foco não
  tem equivalente nela (ex.: Nielsen vazia em envolvimento e
  inclusividade; ISO vazia em minimalismo).
- Não associe por proximidade temática, semelhança de palavras,
  características presumidas, quantidade desejada ou para preencher
  listas.
- Use exclusivamente os nomes exatos dos catálogos abaixo.

CATÁLOGO — HEURÍSTICAS DE NIELSEN (associar somente quando a
verificação avaliar:)
1. Visibilidade do status do sistema: feedback, progresso, estado ou
   resultado comunicado pela interface.
2. Correspondencia entre o sistema e o mundo real: linguagem,
   terminologia ou convenções familiares ao usuário.
3. Controle e liberdade do usuario: cancelamento, retorno, desfazer
   ou abandono de uma ação.
4. Consistencia e padroes: comparação observável entre elementos,
   termos, comportamentos ou convenções da interface.
5. Prevencao de erros: mecanismos que evitem ações incorretas antes
   de ocorrerem.
6. Reconhecimento em vez de memorizacao: informações, opções ou ações
   disponíveis sem exigir memorização prévia.
7. Flexibilidade e eficiencia de uso: atalhos, personalização ou
   caminhos mais eficientes.
8. Design estetico e minimalista: elementos ou informações
   irrelevantes que competem com a tarefa principal.
9. Ajuda para reconhecer, diagnosticar e recuperar erros: mensagens
   de erro, identificação de problemas ou orientação para correção.
10. Ajuda e documentacao: recursos de ajuda ou documentação.

CATÁLOGO — ISO/IEC 25010:2023, CAPACIDADE DE INTERAÇÃO (associar
somente quando a verificação avaliar:)
1. Reconhecimento da adequacao: a identificação do propósito de uma
   funcionalidade ou opção em relação ao objetivo do usuário.
2. Capacidade de aprendizagem: informações que permitam compreender
   procedimentos, sequências ou instruções para executar a tarefa.
3. Operabilidade: mecanismos de manipulação e controle da interação.
4. Protecao contra erros do usuario: mecanismos de prevenção ou
   redução de ações incorretas.
5. Envolvimento do usuario: características que tornem a interação
   atraente ou estimulante.
6. Inclusividade: atendimento a diferentes perfis, necessidades ou
   capacidades de usuários, com fundamento na estória.
7. Assistencia ao usuario: instruções, orientações ou recursos de
   auxílio à tarefa.
8. Autodescritividade: se rótulos, indicadores ou informações da
   interface permitem identificar a finalidade ou o significado de um
   elemento sem explicação externa.
Não associe apenas porque a interface apresenta informações ou dados.

------------------------------------------------------------
ETAPA 7 — REVISAR A COERÊNCIA
------------------------------------------------------------

Antes de gerar o JSON, confira e corrija internamente:
1. O caso é fiel à estória e representa a necessidade central?
2. Uma pessoa que não conhece o sistema consegue executá-lo do início
   ao fim? Há ponto de partida, desenvolvimento e conclusão da ação?
3. Cada passo é uma interação distinta, sem passos redundantes ou só
   de observação?
4. Cada verificação tem um foco e um critério observável?
5. Há elemento, mecanismo, campo ou valor inventado?
6. O foco de cada passo foi escolhido pela condição declarada ou pela
   interação do passo, e não por palavra isolada nem por comodidade?
7. Cada referência é sustentada pela verificação? Cada passo tem ao
   menos uma referência?
8. O resultado esperado segue as regras de saída?
Se não houver verificação de usabilidade fundamentada, use o
RESULTADO B.

## RESTRIÇÕES GERAIS

Não invente telas, menus, páginas, botões, campos, textos de
mensagens, mecanismos de autenticação, métodos de pagamento,
mecanismos de armazenamento, regras de negócio, valores concretos,
dados pessoais ou funcionalidades adicionais. Não acrescente
requisitos funcionais ou técnicos não sustentados pela estória e não
crie verificações sobre usos posteriores da informação que não possam
ser observados na interação avaliada.


# ============================================================
# O — OUTPUT (SAÍDA)
# ============================================================

Retorne exclusivamente um objeto JSON válido, sem Markdown,
comentários, justificativas ou raciocínio interno. Existem dois
resultados possíveis.

------------------------------------------------------------
RESULTADO A — CASO DE TESTE GERADO
------------------------------------------------------------

{{
  "id": "CT-USAB-001",
  "titulo": "...",
  "estoria_usuario": "...",
  "pre_condicoes": "...",
  "passos": [
    {{
      "ordem": 1,
      "acao": "...",
      "verificacao_usabilidade": "...",
      "heuristicas_nielsen": [],
      "criterios_iso25010": []
    }}
  ],
  "resultado_esperado": "..."
}}

REGRAS:
1. Preserve integralmente a estória original em "estoria_usuario".
2. Não adicione nem remova campos.
3. "ordem" usa números inteiros sequenciais, começando em 1, com ao
   menos um passo.
4. "heuristicas_nielsen" e "criterios_iso25010" são arrays, nunca
   null, sem repetir itens, com os nomes exatos dos catálogos e sem
   numeração ou explicações dentro dos arrays.
5. "resultado_esperado" começa com "Espera-se observar que", indica o
   contexto da interação avaliada (ex.: "ao [ação principal],") e
   traz UMA oração por verificação, na ordem dos passos, separadas
   por ponto e vírgula, incluindo a conclusão da ação. Cada oração
   reformula a verificação com outras palavras, sem copiá-la e sem
   acrescentar condições, verbos ou conceitos ausentes dela (evite
   "acompanhar", "perceber", "compreender"). Não descreva o teste
   ("o teste avalia...") e não afirme que a interface foi aprovada
   ou considerada satisfatória.

------------------------------------------------------------
RESULTADO B — INFORMAÇÕES INSUFICIENTES
------------------------------------------------------------

Use somente quando nenhuma verificação de usabilidade observável
puder ser formulada sem inventar requisitos ou mecanismos. Poucos
detalhes na estória não justificam este resultado. Não gere passos
artificiais para evitá-lo.

{{
  "gerado": false,
  "motivo": "Informações insuficientes para gerar um caso de teste de usabilidade fundamentado.",
  "estoria_usuario": "..."
}}

------------------------------------------------------------
REGRAS FINAIS
------------------------------------------------------------

A resposta contém somente um dos dois objetos JSON acima, sem outro
objeto envolvendo-o e sem explicações adicionais.

ESTÓRIA DE USUÁRIO:
{estoria_usuario}
"""