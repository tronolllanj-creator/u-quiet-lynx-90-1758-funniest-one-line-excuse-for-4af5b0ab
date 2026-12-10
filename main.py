"""
Writes a specific humorous excuse line to entry.txt in the designated output directory.
"""

import os
import pathlib

LINE = "Sorry I am late, but my GPS filed for emotional incompatibility halfway here and demanded I drop it off at a Best Buy before it would speak to me again.\n"

def main():
    content = LINE
    
    # Validate content
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content failed validation checks.")
    
    # Determine primary output directory
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = pathlib.Path(out_dir_env) / "entry.txt"
    
    # Write to primary output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content, encoding="utf-8")
    
    # Best-effort write to /output/entry.txt if primary is different
    default_path = pathlib.Path("/output/entry.txt")
    if output_path.resolve() != default_path.resolve():
        try:
            default_path.parent.mkdir(parents=True, exist_ok=True)
            default_path.write_text(content, encoding="utf-8")
        except Exception:
            pass
            
    print(output_path)
    print(len(content))  # done

if __name__ == "__main__":
    main()
