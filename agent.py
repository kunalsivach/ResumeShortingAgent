import json
import os

import fitz
from dotenv import load_dotenv
from openai import OpenAI

from dataModeling import model_resumes
from extraction import extract_resumes
from firstStageSort import rank_candidates


def main():
    while True:
        try:
            folder_path = input(
                "Enter the folder path containing resumes: "
            ).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nResume extraction cancelled.")
            return

        try:
            resumes = extract_resumes(folder_path)
        except (NotADirectoryError, OSError, fitz.FileDataError):
            resumes = []

        if resumes:
            break
        print("This path doesn't contain PDF files. Please enter another path.")

    print(f"Extracted text from {len(resumes)} PDF file(s).")

    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "OPENAI_API_KEY is missing. Add your API key to the .env file first."
        )

    client = OpenAI(base_url=os.getenv("OPENAI_API_BASE") or None)
    model = os.getenv("OPENAI_MODEL", "deepseek-flash")
    try:
        structured_resumes = model_resumes(resumes, client, model)
    except ValueError as exc:
        raise SystemExit(f"Could not structure resumes: {exc}") from exc

    print("Structured resume data:")
    print(json.dumps(structured_resumes, indent=2, ensure_ascii=False))

    try:
        rankings = rank_candidates(structured_resumes, client, model)
    except (FileNotFoundError, OSError, ValueError) as exc:
        raise SystemExit(f"Could not rank candidates: {exc}") from exc

    print("\nCandidates ranked against the job description:")
    for result in rankings:
        candidate_name = result["candidate"].get("name") or "Unknown candidate"
        print(
            f"\nRank {result['rank']}: {candidate_name} "
            f"(score: {result['score']}/100)"
        )
        print(f"Why: {result['reason']}")
        print(f"Resume: {result['file_path']}")

    conversation = []

    print("Agent ready. Type 'exit' or 'quit' to stop.")

    while True:
        try:
            message = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if message.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break
        if not message:
            continue

        conversation.append({"role": "user", "content": message})
        response = client.chat.completions.create(
            model=model,
            messages=conversation,
        )
        answer = response.choices[0].message.content
        print(f"\nAgent: {answer}")
        conversation.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
