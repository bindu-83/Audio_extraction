import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2025-03-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
)
Azure_model = os.getenv("AZURE_OPENAI_SUMMARY_MODEL")
CHAT_MODEL = os.getenv("AZURE_OPENAI_SUMMARY_MODEL")  

def audio_to_summary(file_path: str):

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
        print(" Transcription done!")

        
        summary_response = client.chat.completions.create(
            model= Azure_model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Provide a complete and detailed summary of the entire interview call.\n\n"
                        "Include:\n"
                        "- Who the recruiter is and purpose of the call\n"
                        "- Candidate responses and background\n"
                        "- Salary discussion (current and expected CTC)\n"
                        "- Notice period\n"
                        "- Skills and experience discussed\n"
                        "- Job preferences (location, work mode)\n"
                        "- Reason for job change\n"
                        "- Tools and technologies mentioned\n"
                        "- Final discussion or closing\n\n"
                        "Write it as a clear paragraph."
                    )
                },
                {
                    "role": "user",
                    "content": transcript
                }
            ]
        )

        summary = summary_response.choices[0].message.content

        print("\n SUMMARY:\n")
        print(summary)

    except Exception as e:
        print(" Error:", str(e))


if __name__ == "__main__":
    file_path = r"C:\Users\Bindu\Downloads\test2-call.mp3"
    audio_to_summary(file_path)