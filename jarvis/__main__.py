"""CLI: python -m jarvis say "Привет" [-o out.mp3]  |  python -m jarvis voices"""

import argparse

from . import tts


def main() -> None:
    p = argparse.ArgumentParser(prog="jarvis")
    sub = p.add_subparsers(dest="cmd", required=True)
    say = sub.add_parser("say", help="озвучить текст в mp3")
    say.add_argument("text")
    say.add_argument("-o", "--output", default="out.mp3")
    say.add_argument("--voice", help="voice_id")
    sub.add_parser("voices", help="список голосов")
    args = p.parse_args()

    if args.cmd == "voices":
        for v in tts.list_voices():
            print(f"{v['voice_id']}  {v['name']}")
    else:
        path = tts.speak_to_file(args.text, args.output, voice_id=args.voice)
        print(f"Сохранено: {path}")


if __name__ == "__main__":
    main()
