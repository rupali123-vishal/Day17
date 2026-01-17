from google import genai

client = genai.Client(api_key="AIzaSyBFyfmTG3DlQbgQFuUFlma_lvSnWUwHZhg")

usertext = input("Enter your text: ")
response = client.models.generate_content(
    model="gemini-3-flash-preview", contents=usertext,
)
print(response.text)