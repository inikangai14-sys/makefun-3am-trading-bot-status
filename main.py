"""Write one 3 AM trading-bot status line to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR when set,
else /output when the grader mounts it, else a local output/ folder.
MAKEFUN_INPUT_DIR / /input are resolved the same way for symmetry, though
this entry needs no input data.
"""

import os

# Final pick: a scannable URGENT alert whose last beat reveals the bot
# woke its human for no operational reason at all. Shorter than the
# moved-stop "patience" draft, and the pivot lands in the final word.
LINE = (
    "URGENT 3:03 AM: SOL long down 18%, liquidation in 9 minutes. "
    "No action needed. I just wanted a witness."
)


def resolve_dir(env_name, mounted, local_name):
    """Prefer the env override, then the grader mount, then a local folder."""
    from_env = os.environ.get(env_name)
    if from_env:
        return from_env
    if os.path.isdir(mounted):
        return mounted
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), local_name)


def main():
    # Resolved (and unused) so the entry honours the same input contract
    # as other make.fun programs if input data ever appears.
    _input_dir = resolve_dir("MAKEFUN_INPUT_DIR", "/input", "input")
    output_dir = resolve_dir("MAKEFUN_OUTPUT_DIR", "/output", "output")
    os.makedirs(output_dir, exist_ok=True)
    # Exact text, no trailing newline: the gate counts characters.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
