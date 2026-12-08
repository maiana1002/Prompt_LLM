
import re

from app.models.historia_usuario import HistoriaUsuario


# Verifica se o texto contém mais de uma história de usuário.
def contem_multiplas_historias(texto: str) -> bool:
    padrao = (
        r"\bcomo\s+[^,\n]+,\s*"
        r"(?:eu\s+)?(?:quero|desejo)\s+"
    )

    ocorrencias = re.findall(
        padrao,
        texto,
        flags=re.IGNORECASE
    )

    return len(ocorrencias) > 1


def validar_historia_usuario(texto: str):

    # Verifica se foi informado algum texto.
    if not texto or not texto.strip():
        return {
            "valida": False,
            "mensagem": "A história de usuário não pode estar vazia."
        }

    texto = texto.strip()

    # Impede que múltiplas histórias sejam enviadas juntas.
    if contem_multiplas_historias(texto):
        return {
            "valida": False,
            "mensagem": (
                "A entrada contém mais de uma história de usuário. "
                "Informe apenas uma história por vez."
            )
        }

    # Padrão esperado:
    # Como [perfil], quero/desejo [ação], para [benefício].
    padrao = (
        r"Como\s+([^,\n]+),\s*"
        r"(?:eu\s+)?(?:quero|desejo)\s+"
        r"([^,\n]+),\s*"
        r"para\s+(.+?)\.?"
    )

    # Valida o texto completo.
    resultado = re.fullmatch(
        padrao,
        texto,
        flags=re.IGNORECASE
    )

    if not resultado:
        return {
            "valida": False,
            "mensagem": (
                "Estória de usuário fora do padrão esperado. "
                "Utilize: Como [perfil], quero/desejo [ação], "
                "para [benefício]."
            )
        }

    perfil = resultado.group(1).strip()
    acao = resultado.group(2).strip()
    beneficio = resultado.group(3).strip()

    try:
        historia = HistoriaUsuario(
            perfil=perfil,
            acao=acao,
            beneficio=beneficio
        )

        return {
            "valida": True,
            "dados": historia.model_dump()
        }

    except ValueError as erro:
        return {
            "valida": False,
            "mensagem": str(erro)
        }
