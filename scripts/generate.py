import os
import json
from datetime import datetime
from pathlib import Path
from openai import OpenAI

PROJECT = "The Lost Property Office"

def generate_episode():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing.")

    client = OpenAI(api_key=api_key)

    prompt = """
    Create the next episode of The Lost Property Office.

    Format:
    - 30 to 60 seconds
    - Faceless cinematic horror mystery
    - Atmospheric night-time municipal lost property office
    - No faces
    - Strong opening hook
    - Suspenseful ending that encourages comments
    - Preserve the established series continuity

    Return JSON with:
    title, narration, scenes, sound_design, caption
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    result = response.output_text
    episode = json.loads(result)

    output = Path("output")
    output.mkdir(exist_ok=True)

    filename = datetime.now().strftime("episode_%Y%m%d_%H%M%S.json")

    with open(output / filename, "w", encoding="utf-8") as file:
        json.dump(episode, file, ensure_ascii=False, indent=2)

    print(f"Episode created: {filename}")

if __name__ == "__main__":
    generate_episode()
