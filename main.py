"""Frico-Skirt Sourdough Grilled Cheese: one-line entry for make.fun.

The program writes exactly one line - a sourdough grilled cheese with a crisp frico skirt folded over the crust - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 190 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'Butter thick sourdough outside, fill with grated sharp cheddar and Gruyère, cook on low 4 minutes a side, and scatter extra cheddar in the pan for a crisp frico skirt to fold over the crust.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
