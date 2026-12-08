from openai import (
    OpenAI,
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
    APIStatusError
)

from app.models.caso_teste import CasoTeste


client = OpenAI()


def gerar_caso_teste(prompt: str):

    try:
        response = client.responses.parse(
            model="gpt-5.6-terra",
            input=prompt,
            text_format=CasoTeste,
            timeout=60
        )

        if response.output_parsed is None:
            return {
                "sucesso": False,
                "erro": "A API não retornou um caso de teste válido."
            }

        return {
            "sucesso": True,
            "dados": response.output_parsed
        }

    except AuthenticationError:
        return {
            "sucesso": False,
            "erro": "Falha de autenticação com a API."
        }

    except RateLimitError:
        return {
            "sucesso": False,
            "erro": "Limite de requisições ou créditos da API atingido."
        }

    except APITimeoutError:
        return {
            "sucesso": False,
            "erro": "A API demorou muito para responder."
        }

    except APIConnectionError:
        return {
            "sucesso": False,
            "erro": "Não foi possível estabelecer conexão com a API."
        }

    except APIStatusError as erro:
        return {
            "sucesso": False,
            "erro": f"Erro retornado pela API. Status: {erro.status_code}"
        }

    except Exception as erro:
        return {
            "sucesso": False,
            "erro": f"Erro inesperado durante a geração: {str(erro)}"
        }