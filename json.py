import os
import json
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2025-03-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
)
Azure_model = os.getenv("AZURE_OPENAI_SUMMARY_MODEL")
def audio_to_json(file_path: str):

    if not os.path.exists(file_path):
        print(" File not found:", file_path)
        return
    
    print(" File found:", file_path)

    try:
        
        with open(file_path, "rb") as audio_file:
            response = client.audio.transcriptions.create(
                model="gpt-4o-transcribe",   
                file=audio_file
            )

        transcript = response.text
        print("\n Transcription done!")

        
        chat_response = client.chat.completions.create(
            model=Azure_model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Convert the following interview transcript into JSON.\n"
                        "Identify who is the recruiter and who is the candidate.\n"
                        "Return in JSON format only:\n"
                        "{ \"conversation\": [ {\"speaker\": \"recruiter\", \"text\": \"...\"} ] }"
                    )
                },
                {
                    "role": "user",
                    "content": transcript
                }
            ]
        )

        result = chat_response.choices[0].message.content

        result = result.strip("```json").strip("```")  

        json_data = json.loads(result)

        print("\n JSON OUTPUT:\n")
        print(json.dumps(json_data, indent=4))

    except Exception as e:
        print(" Error:", str(e))


if __name__ == "__main__":
    file_path = r"C:\Users\Bindu\Downloads\test2-call.mp3"
    audio_to_json(file_path)