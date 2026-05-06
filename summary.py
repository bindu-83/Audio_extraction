import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2025-03-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
)

def audio_to_summary(file_path: str):

    # Check file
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
        print("\n Transcription done!",transcript)

        
        summary_response = client.chat.completions.create(
            model="chat-summary",   
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Summarize this interview call with key details:\n"
                        "- Current CTC\n"
                        "- Expected CTC\n"
                        "- Notice period\n"
                        "- Skills\n"
                        "- Location preference\n"
                        "- Reason for job change\n"
                        "Give output in clear bullet points."
                    )
                },
                {
                    "role": "user",
                    "content": transcript
                }
            ]
        )

        summary = summary_response.choices[0].message.content

        print("\n Summary:\n")
        print(summary)

    except Exception as e:
        print("Error:", str(e))


if __name__ == "__main__":
    file_path = r"C:\Users\Bindu\Downloads\test2-call.mp3"
    audio_to_summary(file_path)