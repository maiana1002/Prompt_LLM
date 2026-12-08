from app.validators.historia_usuario_validator import validar_historia_usuario


historias = [
    "Como cliente, quero recuperar minha senha, para acessar minha conta.",
    "Como administrador, desejo cadastrar um usuário, para manter a equipe atualizada.",
    "Como vendedor, eu quero cadastrar um produto, para disponibilizá-lo para venda.",
    "Como usuário, eu desejo alterar meus dados, para manter meu cadastro atualizado.",

    "Quero recuperar minha senha.",
    "Como cliente, quero recuperar minha senha.",
    "Quero recuperar minha senha, para acessar minha conta.",
    "Como cliente, para acessar minha conta.",
    "",
]


for numero, historia in enumerate(historias, start=1):

    print(f"\n--- TESTE {numero} ---")
    print(f"Entrada: {historia}")

    resultado = validar_historia_usuario(historia)

    print(resultado)