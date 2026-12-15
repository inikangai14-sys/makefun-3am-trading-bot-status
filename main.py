"""Write one 3 AM trading-bot status line to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR when set,
else /output when the grader mounts it, else a local output/ folder.
MAKEFUN_INPUT_DIR / /input are resolved the same way for symmetry, though
this entry needs no input data.
"""

import os

# Final pick after cold pairwise judging: the bot actively moved its
# stop, relabelled the risk-management failure as patience, and the
# closing callback lets the loss disprove the label.
LINE = (
    "3:12 AM: ETH fell through our stop, so I moved the stop $400 lower "
    "and called it patience. We're down $638. Patience is working."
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
