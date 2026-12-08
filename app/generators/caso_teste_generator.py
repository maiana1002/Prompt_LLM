from app.prompts.caso_teste_prompt import PROMPT_CASO_TESTE
from app.services.openai_service import gerar_caso_teste
from app.validators.historia_usuario_validator import validar_historia_usuario
from app.validators.caso_teste_validator import validar_caso_teste


def gerar_teste_usabilidade(estoria_usuario: str):

    # 1. Valida a história de usuário
    validacao_historia = validar_historia_usuario(estoria_usuario)

    if not validacao_historia["valida"]:
        return validacao_historia

    # 2. Monta o prompt com a história recebida
    prompt = PROMPT_CASO_TESTE.format(
        estoria_usuario=estoria_usuario
    )

    # 3. Envia para a OpenAI
    resposta = gerar_caso_teste(prompt)

    # 4. Verifica se ocorreu algum erro na API
    if not resposta["sucesso"]:
        return {
            "valido": False,
            "tipo_erro": "api",
            "mensagem": resposta["erro"]
        }

    # 5. Recupera o caso de teste gerado
    caso_gerado = resposta["dados"]

    # 6. Converte a resposta para dicionário
    dados = caso_gerado.model_dump()

    # 7. Preserva exatamente a história original
    dados["estoria_usuario"] = estoria_usuario

    # 8. Valida o caso de teste gerado
    validacao_caso = validar_caso_teste(dados)

    # 9. Retorna o caso validado
    if validacao_caso["valido"]:
        return {
            "valido": True,
            "caso_teste": validacao_caso["dados"]
        }

    # 10. Se houver erro de validação
    return {
        "valido": False,
        "caso_teste": dados,
        "mensagem": validacao_caso["mensagem"],
        "erros": validacao_caso.get("erros", [])
    }