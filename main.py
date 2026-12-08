import argparse
import os
import random

HOOK_TEMPLATES = [
    "Nobody talks about what really happens when you try {topic}...",
    "Stop scrolling if you want to understand {topic} in 30 seconds.",
    "I tested {topic} so you don't have to — here is the truth.",
    "3 mistakes almost everyone makes with {topic}:",
    "The hidden psychology behind {topic} will blow your mind."
]

def generate_hooks(topic: str, count: int = 3):
    print(f"\n🔥 Viral Hooks for: '{topic}'\n" + "-" * 40)
    selected = random.sample(HOOK_TEMPLATES, min(count, len(HOOK_TEMPLATES)))
    for idx, hook in enumerate(selected, 1):
        print(f"{idx}. {hook.format(topic=topic)}")
    print()

def transcribe_media(file_path: str):
    if not os.path.exists(file_path):
        print(f"❌ Error: File '{file_path}' not found.")
        return
    try:
        import whisper
    except ImportError:
        print("⚠️ Whisper not installed. Run: pip install -r requirements.txt")
        return

    print(f"🎙️ Transcribing '{file_path}' locally...")
    model = whisper.load_model("base")
    result = model.transcribe(file_path)
    srt_path = os.path.splitext(file_path)[0] + ".srt"

    with open(srt_path, "w", encoding="utf-8") as f:
        for i, seg in enumerate(result["segments"], 1):
            start = format_timestamp(seg["start"])
            end = format_timestamp(seg["end"])
            f.write(f"{i}\n{start} --> {end}\n{seg['text'].strip()}\n\n")

    print(f"✅ Captions saved to: {srt_path}")

def format_timestamp(seconds: float) -> str:
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hrs:02}:{mins:02}:{secs:02},{millis:03}"

def main():
    parser = argparse.ArgumentParser(description="AI Shorts Toolkit - Free Hooks & Local Captions")
    parser.add_argument("--topic", type=str, help="Topic to generate viral hooks for")
    parser.add_argument("--transcribe", type=str, help="Path to video/audio file for .srt captions")
    args = parser.parse_args()

    if args.topic:
        generate_hooks(args.topic)
    elif args.transcribe:
        transcribe_media(args.transcribe)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
