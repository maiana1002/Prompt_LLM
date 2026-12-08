from pydantic import BaseModel, field_validator


class HistoriaUsuario(BaseModel):
    perfil: str
    acao: str
    beneficio: str

    @field_validator("perfil", "acao", "beneficio")
    @classmethod
    def campo_nao_vazio(cls, valor):
        if not valor or len(valor.strip()) < 3:
            raise ValueError("Campo insuficiente ou vazio")

        return valor.strip()