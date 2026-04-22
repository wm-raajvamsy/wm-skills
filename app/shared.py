"""Shared utilities for the WaveMaker Generation Agent.

Provides skill/rule loading, system prompt construction, tool definitions,
tool execution, image encoding, CLI input helpers, and provider config.
"""

import base64
import json
import re
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
SKILLS_DIR = PROJECT_DIR / "skills"
OUTPUT_DIR = PROJECT_DIR / "output"

PROVIDER_CLAUDE = {
    "label": "Claude Sonnet 4.6 (Anthropic API)",
    "model": "claude-sonnet-4-6",
    "max_tokens": 12384,
    "pricing": {
        "input": 3.00,
        "output": 15.00,
        "cache_write": 3.75,
        "cache_read": 0.30,
    },
}

PROVIDER_GEMINI = {
    "label": "Gemini 3.1 Pro (Google API)",
    "model": "gemini-3.1-pro-preview",
    "max_tokens": 16384,
    "pricing": {
        "input": 2.0,
        "output": 12.0,
        "cache_write": 0.0,
        "cache_read": 0.0,
    },
}

PROVIDER = PROVIDER_CLAUDE

MEDIA_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
}

# ---------------------------------------------------------------------------
# Skill & rule loading
# ---------------------------------------------------------------------------


def _strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        end = text.find("---", 3)
        if end != -1:
            return text[end + 3:].strip()
    return text


def load_rules() -> str:
    """Load the WaveMaker styling rules, checking multiple locations."""
    candidates = [
        PROJECT_DIR / "rules" / "wavemaker-styling.md",
        PROJECT_DIR / ".cursor" / "rules" / "wavemaker-styling.mdc",
        Path.home() / ".cursor" / "rules" / "wavemaker-styling.mdc",
    ]
    for path in candidates:
        if path.exists():
            return _strip_frontmatter(path.read_text())
    return ""


def load_skill_index() -> dict:
    """Scan skills/ and build an index: name -> description, file path, refs."""
    skills: dict = {}
    if not SKILLS_DIR.exists():
        return skills

    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            continue

        name = skill_dir.name
        raw = skill_file.read_text()

        description = ""
        if raw.startswith("---"):
            end = raw.find("---", 3)
            if end != -1:
                fm = raw[3:end]
                m = re.search(r"description:\s*>\s*\n((?:\s+.*\n)*)", fm)
                if m:
                    description = " ".join(
                        line.strip() for line in m.group(1).strip().splitlines()
                    )
                else:
                    m = re.search(r"description:\s*(.+)", fm)
                    if m:
                        description = m.group(1).strip()

        refs_dir = skill_dir / "references"
        references = {}
        if refs_dir.exists():
            for ref in sorted(refs_dir.glob("*.md")):
                references[ref.stem] = str(ref)

        skills[name] = {
            "description": description,
            "skill_file": str(skill_file),
            "references": references,
        }
    return skills


# ---------------------------------------------------------------------------
# System prompt
# ---------------------------------------------------------------------------


def build_system_prompt(rules: str, skills: dict) -> str:
    parts = [
        (
            "You are a WaveMaker code-generation agent. You convert Figma designs, "
            "UI screenshots, and text descriptions into WaveMaker React Native markup, "
            "design tokens (JSON), and model-variable definitions."
        ),
        "",
        "# Mandatory Rules (always enforced)",
        "",
        rules,
        "",
        "# Available Skills",
        "",
        (
            "Determine which skill matches the user's request. "
            "Use `load_skill` to read the full instructions, then `load_reference` "
            "for any supporting docs the skill tells you to read. "
            "Follow the skill's phased workflow. Write every output file with `write_file`."
        ),
        "",
    ]

    for name, info in skills.items():
        refs = ", ".join(info["references"]) if info["references"] else "none"
        parts.append(f"## {name}")
        parts.append(info["description"])
        parts.append(f"References: {refs}")
        parts.append("")

    parts.extend([
        "# Output Convention",
        "",
        "Write files under `components/<PageName>/` using `write_file`.",
        "",
        "Typical structure:",
        "```",
        "components/<PageName>/",
        "├── <PageName>.markup.xml",
        "├── tokens/",
        "│   ├── button/button.json",
        "│   ├── label/label.json",
        "│   ├── container/container.json",
        "│   └── ... (one per styled widget type)",
        "└── variables.json",
        "```",
    ])
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Tool definitions (canonical format, converted per-provider)
# ---------------------------------------------------------------------------

TOOL_DEFS = [
    {
        "name": "load_skill",
        "description": (
            "Read the full SKILL.md for a skill. "
            "Always call this before executing a skill workflow."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "skill_name": {
                    "type": "string",
                    "description": "Skill directory name, e.g. 'screenshot-to-wavemaker'",
                }
            },
            "required": ["skill_name"],
        },
    },
    {
        "name": "load_reference",
        "description": "Read a reference document from a skill's references/ folder.",
        "parameters": {
            "type": "object",
            "properties": {
                "skill_name": {
                    "type": "string",
                    "description": "Skill directory name",
                },
                "reference_name": {
                    "type": "string",
                    "description": "File stem without .md, e.g. 'widget-defaults'",
                },
            },
            "required": ["skill_name", "reference_name"],
        },
    },
    {
        "name": "write_file",
        "description": "Write content to an output file. Creates parent directories automatically.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": (
                        "Relative path under the output directory, "
                        "e.g. 'components/Home/Home.markup.xml'"
                    ),
                },
                "content": {
                    "type": "string",
                    "description": "File content to write",
                },
            },
            "required": ["path", "content"],
        },
    },
    {
        "name": "list_output_files",
        "description": "List all files that have already been written to the output directory.",
        "parameters": {
            "type": "object",
            "properties": {},
        },
    },
]


def tools_anthropic() -> list[dict]:
    """Anthropic tool format (input_schema)."""
    return [
        {"name": t["name"], "description": t["description"], "input_schema": t["parameters"]}
        for t in TOOL_DEFS
    ]


def tools_gemini() -> list[dict]:
    """Gemini tool format."""
    return [
        {
            "function_declarations": [
                {
                    "name": t["name"],
                    "description": t["description"],
                    "parameters": t["parameters"],
                }
                for t in TOOL_DEFS
            ]
        }
    ]



def handle_tool(name: str, inp: dict, skills: dict) -> str:
    """Execute a tool call and return the result string."""
    if name == "load_skill":
        sn = inp["skill_name"]
        if sn not in skills:
            return f"Error: unknown skill '{sn}'. Available: {', '.join(skills)}"
        return Path(skills[sn]["skill_file"]).read_text()

    if name == "load_reference":
        sn = inp["skill_name"]
        rn = inp["reference_name"]
        if sn not in skills:
            return f"Error: unknown skill '{sn}'."
        refs = skills[sn]["references"]
        if rn not in refs:
            return f"Error: reference '{rn}' not found. Available: {', '.join(refs)}"
        return Path(refs[rn]).read_text()

    if name == "write_file":
        fp = OUTPUT_DIR / inp["path"]
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_text(inp["content"])
        return f"Written {fp.relative_to(OUTPUT_DIR)} ({len(inp['content'])} bytes)"

    if name == "list_output_files":
        if not OUTPUT_DIR.exists():
            return "No files yet."
        files = sorted(
            str(f.relative_to(OUTPUT_DIR))
            for f in OUTPUT_DIR.rglob("*")
            if f.is_file()
        )
        return "\n".join(files) if files else "No files yet."

    return f"Error: unknown tool '{name}'"


# ---------------------------------------------------------------------------
# Image helpers
# ---------------------------------------------------------------------------


_MAGIC_BYTES = [
    (b"\x89PNG\r\n\x1a\n", "image/png"),
    (b"\xff\xd8\xff",       "image/jpeg"),
    (b"GIF87a",             "image/gif"),
    (b"GIF89a",             "image/gif"),
    (b"RIFF",               "image/webp"),  # RIFF....WEBP
]


def _detect_media_type(data: bytes, ext: str) -> str:
    """Detect actual image media type from magic bytes, falling back to extension."""
    for magic, mt in _MAGIC_BYTES:
        if data[:len(magic)] == magic:
            return mt
    return MEDIA_TYPES.get(ext, "image/png")


def encode_image(path: str) -> tuple[str, str]:
    p = Path(path)
    data = p.read_bytes()
    mt = _detect_media_type(data, p.suffix.lower())
    return base64.standard_b64encode(data).decode(), mt


# ---------------------------------------------------------------------------
# CLI input helpers
# ---------------------------------------------------------------------------


def prompt_input(label: str, allow_file: bool = True) -> str:
    """Read a single-line input, or load from a .txt file if a path is given."""
    raw = input(f"{label}: ").strip()
    if allow_file and raw and Path(raw).suffix == ".txt" and Path(raw).exists():
        content = Path(raw).read_text().strip()
        preview = content[:80].replace("\n", " ")
        print(f"  Loaded from {Path(raw).name} ({len(content)} chars): {preview}...")
        return content
    return raw


def collect_image_paths() -> list[str]:
    """Ask for image paths one per line. Empty line finishes."""
    paths: list[str] = []
    print("Image path(s) — one per line, empty line when done:")
    while True:
        try:
            raw = input("  image> ").strip().strip("'\"")
        except (EOFError, KeyboardInterrupt):
            break
        if not raw:
            break
        p = Path(raw)
        if not p.exists():
            print(f"    Not found: {raw}")
            continue
        if p.suffix.lower() not in MEDIA_TYPES:
            print(f"    Unsupported format: {p.suffix} (use png/jpg/gif/webp)")
            continue
        paths.append(str(p))
        print(f"    Added: {p.name}")
    return paths


def print_stats(stats: dict, pricing: dict, elapsed: float) -> None:
    """Print token usage and cost summary."""
    cost_input = (stats["input"] / 1_000_000) * pricing["input"]
    cost_output = (stats["output"] / 1_000_000) * pricing["output"]
    cost_cache_w = (stats["cache_write"] / 1_000_000) * pricing["cache_write"]
    cost_cache_r = (stats["cache_read"] / 1_000_000) * pricing["cache_read"]
    cost_total = cost_input + cost_output + cost_cache_w + cost_cache_r

    print()
    print("-" * 50)
    print(f"  Time       : {elapsed:.1f}s")
    print(f"  API calls  : {stats['api_calls']}")
    print(f"  Input      : {stats['input']:,} tokens  (${cost_input:.4f})")
    print(f"  Output     : {stats['output']:,} tokens  (${cost_output:.4f})")
    if stats["cache_write"] or stats["cache_read"]:
        print(f"  Cache write: {stats['cache_write']:,} tokens  (${cost_cache_w:.4f})")
        print(f"  Cache read : {stats['cache_read']:,} tokens  (${cost_cache_r:.4f})")
    print(f"  Total cost : ${cost_total:.4f}")
    print("-" * 50)
    print()
