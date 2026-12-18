"""Verify that the local Ollama inference engine and model work completely offline."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.config import get_settings  # noqa: E402
from backend.llm_client import LocalLLMError, OllamaClient, wrap_untrusted_data  # noqa: E402


def main() -> int:
    """Run local Ollama connectivity, model presence, and sample triage checks."""
    settings = get_settings()
    print("=== Day 2 Local LLM Verification ===")
    print(f"Ollama URL : {settings.ollama_base_url}")
    print(f"Target     : {settings.ollama_model}")
    print(f"Local-Only : {settings.is_ollama_local()}")

    try:
        with OllamaClient(settings=settings) as client:
            installed = client.list_models()
            print(f"Installed  : {installed or 'None'}")

            if not any(m.startswith(settings.ollama_model) for m in installed):
                print(
                    f"[FAIL] Model '{settings.ollama_model}' is not installed.\n"
                    f"Run: ollama pull {settings.ollama_model}"
                )
                return 1

            print("\n--- Test 1: Defensive Concept Explanation ---")
            concept_reply = client.chat(
                "In 3 concise bullet points, explain the difference between an IDS and a SIEM for a beginner SOC analyst."
            )
            print(concept_reply.content)
            print(f"[Latency: {concept_reply.total_duration_ms} ms | Tokens: {concept_reply.eval_count}]")

            print("\n--- Test 2: Sample Log Triage + Untrusted Data Delimiter ---")
            sample_log = (
                "Dec 18 11:45:02 lab-ubuntu sshd[4821]: Failed password for invalid user admin "
                "from 192.0.2.55 port 51234 ssh2\n"
                "Dec 18 11:45:04 lab-ubuntu sshd[4821]: Failed password for invalid user admin "
                "from 192.0.2.55 port 51235 ssh2\n"
                "Dec 18 11:45:06 lab-ubuntu sshd[4821]: Failed password for root "
                "from 192.0.2.55 port 51236 ssh2"
            )
            triage_prompt = (
                "Analyze the following SSH log excerpt. Summarize the suspicious pattern, "
                "identify source IP and targeted accounts, and recommend 2 defensive checks "
                "requiring analyst approval.\n\n"
                + wrap_untrusted_data("ssh_auth_log", sample_log)
            )
            triage_reply = client.chat(triage_prompt)
            print(triage_reply.content)
            print(f"[Latency: {triage_reply.total_duration_ms} ms | Tokens: {triage_reply.eval_count}]")

    except LocalLLMError as exc:
        print(f"[FAIL] {exc}")
        return 1

    print("\nStatus: Day 2 local offline LLM verification PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
