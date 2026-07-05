from google import genai
from PIL import ImageGrab
import time
import os

client = genai.Client()

#Short Prompt
prompt = """Analyze screen:
Reply ONLY with
WORKING or SLACKING"""

print("AI Boss is active... Press CTRL+C to stop. \n")

while True:
    #Capture screen
    img = ImageGrab.grab()
    img.save("screen.png")

    #Get AI Verdict
    res = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents = [img, prompt]
    )

    print(f"Verdict: {res.text.strip()}") 

    if "SLACKING" in res.text:
        os.system('powershell -c "(New-Object -ComObject SAPI.SpVoice).Speak(\'Get back to work!\')"')
        os.system("taskkill /F /IM chrome.exe >nul 2>&1")


    time.sleep(10)
