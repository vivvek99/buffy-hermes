#!/usr/bin/env python3
"""
analyze_codebase.py — Fast codebase analysis with structured output for Buffy Hermes.

Supports JSON, Markdown, and Hermes-mode (compact JSON for agent consumption).
Enhanced from original Xopper/buffy-plugin implementation.
"""

import os
import sys
import json
import argparse
from pathlib import Path
from typing import Dict, List, Any, Optional
from collections import defaultdict

# Supported file extensions and their language mapping
LANG_MAP = {
    '.py': 'Python',
    '.js': 'JavaScript',
    '.ts': 'TypeScript',
    '.jsx': 'React',
    '.tsx': 'React',
    '.java': 'Java',
    '.go': 'Go',
    '.rs': 'Rust',
    '.cpp': 'C++',
    '.c': 'C',
    '.cs': 'C#',
    '.rb': 'Ruby',
    '.php': 'PHP',
    '.swift': 'Swift',
    '.kt': 'Kotlin',
    '.scala': 'Scala',
    '.md': 'Markdown',
    '.json': 'JSON',
    '.yaml': 'YAML',
    '.yml': 'YAML',
    '.toml': 'TOML',
    '.sh': 'Shell',
    '.bash': 'Shell',
    '.zsh': 'Shell',
}

IGNORE_DIRS = {
    '.git', '.hg', '.svn', 'node_modules', '__pycache__', '.venv', 'venv',
    'dist', 'build', '.next', '.nuxt', 'target', 'out', '.cache', '.mypy_cache',
    '.pytest_cache', '.ruff_cache', '.tox', '.nox', 'coverage', 'htmlcov'
}

IGNORE_FILES = {'.DS_Store', 'Thumbs.db', '*.min.js', '*.min.css', 'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml'}


def should_ignore(path: Path) -> bool:
    """Check if path should be ignored."""
    parts = path.parts
    for part in parts:
        if part in IGNORE_DIRS:
            return True
    if path.name in IGNORE_FILES:
        return True
    for pattern in IGNORE_FILES:
        if path.match(pattern):
            return True
    return False


def detect_language(file_path: Path) -> str:
    """Detect programming language from file extension."""
    return LANG_MAP.get(file_path.suffix.lower(), 'Unknown')


def count_lines(file_path: Path) -> Dict[str, int]:
    """Count total, code, comment, and blank lines."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
    except Exception:
        return {'total': 0, 'code': 0, 'comment': 0, 'blank': 0}

    total = len(lines)
    blank = 0
    comment = 0
    code = 0

    for line in lines:
        stripped = line.strip()
        if not stripped:
            blank += 1
        elif stripped.startswith(('#', '//', '/*', '*', '--', '<!--')):
            comment += 1
        else:
            code += 1

    return {'total': total, 'code': code, 'comment': comment, 'blank': blank}


def analyze_directory(root: Path) -> Dict[str, Any]:
    """Perform full codebase analysis."""
    stats: Dict[str, Any] = {
        'total_files': 0,
        'total_lines': 0,
        'languages': defaultdict(lambda: {'files': 0, 'lines': 0}),
        'file_types': defaultdict(int),
        'largest_files': [],
        'config_files': [],
        'package_files': [],
        'test_files': 0,
        'source_files': 0,
    }

    file_list: List[Dict[str, Any]] = []

    for dirpath, dirnames, filenames in os.walk(root):
        # Prune ignored directories in-place
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]

        for filename in filenames:
            file_path = Path(dirpath) / filename
            if should_ignore(file_path):
                continue

            rel_path = str(file_path.relative_to(root))
            lang = detect_language(file_path)
            line_stats = count_lines(file_path)

            stats['total_files'] += 1
            stats['total_lines'] += line_stats['total']
            stats['languages'][lang]['files'] += 1
            stats['languages'][lang]['lines'] += line_stats['total']
            stats['file_types'][file_path.suffix or 'no_ext'] += 1

            file_info = {
                'path': rel_path,
                'language': lang,
                'size_lines': line_stats['total'],
                'code_lines': line_stats['code'],
            }
            file_list.append(file_info)

            # Track special files
            name_lower = filename.lower()
            if name_lower in {'package.json', 'requirements.txt', 'pyproject.toml', 'cargo.toml', 'go.mod', 'pom.xml'}:
                stats['package_files'].append(rel_path)
            if any(x in name_lower for x in ['test', 'spec']):
                stats['test_files'] += 1
            elif file_path.suffix in {'.py', '.js', '.ts', '.go', '.rs', '.java'}:
                stats['source_files'] += 1

            # Track large files
            if line_stats['total'] > 500:
                stats['largest_files'].append({
                    'path': rel_path,
                    'lines': line_stats['total'],
                    'language': lang
                })

    # Sort and limit
    stats['largest_files'] = sorted(stats['largest_files'], key=lambda x: x['lines'], reverse=True)[:10]
    stats['languages'] = dict(stats['languages'])
    stats['file_types'] = dict(stats['file_types'])

    return stats


def format_json(stats: Dict[str, Any], hermes_mode: bool = False) -> str:
    """Return JSON output."""
    if hermes_mode:
        # Compact format for Hermes agents
        compact = {
            'summary': {
                'files': stats['total_files'],
                'lines': stats['total_lines'],
                'languages': len(stats['languages']),
                'tests': stats['test_files'],
            },
            'top_languages': sorted(
                [(k, v['lines']) for k, v in stats['languages'].items()],
                key=lambda x: x[1], reverse=True
            )[:5],
            'package_managers': [os.path.basename(p) for p in stats['package_files'][:3]],
        }
        return json.dumps(compact, indent=2)
    return json.dumps(stats, indent=2)


def format_markdown(stats: Dict[str, Any]) -> str:
    """Return Markdown formatted report."""
    lines = [
        "# Codebase Analysis Report",
        "",
        f"**Total Files:** {stats['total_files']}",
        f"**Total Lines:** {stats['total_lines']:,}",
        f"**Test Files:** {stats['test_files']}",
        f"**Source Files:** {stats['source_files']}",
        "",
        "## Language Distribution",
        "",
        "| Language | Files | Lines |",
        "|----------|-------|-------|",
    ]

    for lang, data in sorted(stats['languages'].items(), key=lambda x: x[1]['lines'], reverse=True):
        lines.append(f"| {lang} | {data['files']} | {data['lines']:,} |")

    lines.extend([
        "",
        "## Largest Files",
        "",
        "| File | Lines | Language |",
        "|------|-------|----------|",
    ])

    for f in stats['largest_files']:
        lines.append(f"| {f['path']} | {f['lines']:,} | {f['language']} |")

    if stats['package_files']:
        lines.extend([
            "",
            "## Package / Dependency Files",
            "",
        ])
        for p in stats['package_files']:
            lines.append(f"- `{p}`")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Analyze codebase structure and metrics.")
    parser.add_argument("path", nargs="?", default=".", help="Root directory to analyze")
    parser.add_argument("--format", choices=["json", "markdown", "md"], default="json",
                        help="Output format")
    parser.add_argument("--hermes-mode", action="store_true",
                        help="Produce compact JSON suitable for Hermes agent consumption")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.is_dir():
        print(f"Error: {root} is not a directory", file=sys.stderr)
        sys.exit(1)

    stats = analyze_directory(root)

    if args.hermes_mode or args.format == "json":
        print(format_json(stats, hermes_mode=args.hermes_mode))
    else:
        print(format_markdown(stats))


if __name__ == "__main__":
    main()
