from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.6-flash",
    input="Say hello to my Amazon Clone application in one sentence."
)

print("Gemini Response:")
print(interaction.output_text)