
import unicodedata

from pydantic import ValidationError

from app.models.caso_teste import CasoTeste


HEURISTICAS_NIELSEN = {
    "Visibilidade do status do sistema",
    "Correspondencia entre o sistema e o mundo real",
    "Controle e liberdade do usuario",
    "Consistencia e padroes",
    "Prevencao de erros",
    "Reconhecimento em vez de memorizacao",
    "Flexibilidade e eficiencia de uso",
    "Design estetico e minimalista",
    "Ajuda para reconhecer, diagnosticar e recuperar erros",
    "Ajuda e documentacao"
}


CRITERIOS_ISO25010 = {
    "Reconhecimento da adequacao",
    "Capacidade de aprendizagem",
    "Operabilidade",
    "Protecao contra erros do usuario",
    "Envolvimento do usuario",
    "Inclusividade",
    "Assistencia ao usuario",
    "Autodescritividade"
}


# Normaliza o texto para comparação, removendo acentos
# e desconsiderando diferenças entre maiúsculas e minúsculas.
def normalizar_texto(texto: str) -> str:
    texto = unicodedata.normalize("NFD", texto)

    texto = "".join(
        caractere
        for caractere in texto
        if unicodedata.category(caractere) != "Mn"
    )

    return texto.lower().strip()


def encontrar_duplicados(lista):
    return {
        item
        for item in lista
        if lista.count(item) > 1
    }


def validar_caso_teste(dados: dict):

    erros = []

    # 1. Validação estrutural com Pydantic
    try:
        caso = CasoTeste.model_validate(dados)

    except ValidationError as erro:
        return {
            "valido": False,
            "mensagem": "Estrutura JSON inválida.",
            "erros": erro.errors()
        }

    # 2. Verifica se existe pelo menos um passo
    if not caso.passos:
        erros.append(
            "O caso de teste deve possuir pelo menos um passo."
        )

    # 3. Valida a ordem dos passos
    ordens = [passo.ordem for passo in caso.passos]

    if len(ordens) != len(set(ordens)):
        erros.append(
            "Existem passos com números de ordem duplicados."
        )

    ordem_esperada = list(range(1, len(caso.passos) + 1))

    if ordens != ordem_esperada:
        erros.append(
            f"A ordem dos passos deve ser sequencial: {ordem_esperada}."
        )

    # 4. Normaliza os conjuntos permitidos
    heuristicas_validas = {
        normalizar_texto(item)
        for item in HEURISTICAS_NIELSEN
    }

    criterios_validos = {
        normalizar_texto(item)
        for item in CRITERIOS_ISO25010
    }

    # 5. Valida cada passo
    for passo in caso.passos:

        # Nielsen
        for heuristica in passo.heuristicas_nielsen:

            if normalizar_texto(heuristica) not in heuristicas_validas:
                erros.append(
                    f"Passo {passo.ordem}: "
                    f"Heurística de Nielsen não permitida: {heuristica}"
                )

        # ISO/IEC 25010
        for criterio in passo.criterios_iso25010:

            if normalizar_texto(criterio) not in criterios_validos:
                erros.append(
                    f"Passo {passo.ordem}: "
                    f"Critério ISO/IEC 25010 não permitido: {criterio}"
                )

        # 6. Verifica heurísticas duplicadas
        duplicados_nielsen = encontrar_duplicados(
            passo.heuristicas_nielsen
        )

        for item in duplicados_nielsen:
            erros.append(
                f"Passo {passo.ordem}: "
                f"Heurística de Nielsen duplicada: {item}"
            )

        # 7. Verifica critérios ISO duplicados
        duplicados_iso = encontrar_duplicados(
            passo.criterios_iso25010
        )

        for item in duplicados_iso:
            erros.append(
                f"Passo {passo.ordem}: "
                f"Critério ISO/IEC 25010 duplicado: {item}"
            )

    # 8. Caso existam erros
    if erros:
        return {
            "valido": False,
            "mensagem": "Foram encontradas inconsistências no caso de teste.",
            "erros": erros
        }

    # 9. Caso esteja tudo correto
    return {
        "valido": True,
        "dados": caso.model_dump()
    }
