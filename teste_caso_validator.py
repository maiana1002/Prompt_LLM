from app.validators.caso_teste_validator import validar_caso_teste


caso_com_erros = {
    "id": "CT-TESTE-001",
    "titulo": "Teste proposital do validador",
    "estoria_usuario": "Como usuário, quero realizar uma ação, para atingir um objetivo.",
    "pre_condicoes": "Usuário possui acesso ao sistema.",
    "passos": [
        {
            "ordem": 1,
            "descricao": "Executar o primeiro passo.",
            "heuristicas_nielsen": [
                "Prevencao de erros",
                "Prevencao de erros",
                "Heuristica inventada"
            ],

            "criterios_iso25010": [
                "Operabilidade",
                "Criterio ISO inventado"
            ]
        },
        {
            "ordem": 3,
            "descricao": "Executar outro passo.",
            "heuristicas_nielsen": [],
            "criterios_iso25010": []
        }
    ],
    "resultado_esperado": "O usuário consegue concluir a interação."
}


resultado = validar_caso_teste(caso_com_erros)

print(resultado)