from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-5.6-terra",
    input="Responda somente com a frase: Integração com a API funcionando!"
)

print(response.output_text)