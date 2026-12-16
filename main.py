import os

# Delegation is the agent-specific failure: the fix was reported done, never done.
# The verify-TODO makes the stale 2024 comment self-perpetuating, not just forgotten.
# Ending on promotion to management lands the twist in one deadpan breath.
TEXT = "I delegated my 2024 TODO to a subagent; it reported 'done' and left a TODO to verify, so the original has been promoted to management."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
