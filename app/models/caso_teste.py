from pydantic import BaseModel, Field, field_validator


class PassoTeste(BaseModel):
    ordem: int = Field(ge=1)
    acao: str
    verificacao_usabilidade: str
    heuristicas_nielsen: list[str]
    criterios_iso25010: list[str]

    @field_validator("acao", "verificacao_usabilidade")
    @classmethod
    def campo_passo_nao_vazio(cls, valor):
        if not valor or len(valor.strip()) < 3:
            raise ValueError("Campo do passo insuficiente ou vazio")

        return valor.strip()


class CasoTeste(BaseModel):
    id: str
    titulo: str
    estoria_usuario: str
    pre_condicoes: str
    passos: list[PassoTeste]
    resultado_esperado: str

    @field_validator(
        "id",
        "titulo",
        "estoria_usuario",
        "pre_condicoes",
        "resultado_esperado"
    )
    @classmethod
    def campo_nao_vazio(cls, valor):
        if not valor or len(valor.strip()) < 3:
            raise ValueError("Campo obrigatório insuficiente ou vazio")

        return valor.strip()