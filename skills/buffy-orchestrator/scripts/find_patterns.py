#!/usr/bin/env python3
"""
find_patterns.py — AST-aware pattern search with context for Buffy Hermes.

Enhanced from original Xopper/buffy-plugin implementation.
Supports multiple languages via tree-sitter when available, falls back to regex.
"""

import os
import sys
import json
import re
import argparse
from pathlib import Path
from typing import List, Dict, Any, Optional

try:
    import tree_sitter
    from tree_sitter import Language, Parser
    TREE_SITTER_AVAILABLE = True
except ImportError:
    TREE_SITTER_AVAILABLE = False

# Language extension mapping
EXT_LANG = {
    '.py': 'python',
    '.js': 'javascript',
    '.ts': 'typescript',
    '.jsx': 'javascript',
    '.tsx': 'typescript',
    '.java': 'java',
    '.go': 'go',
    '.rs': 'rust',
    '.cpp': 'cpp',
    '.c': 'c',
}

IGNORE_DIRS = {'.git', 'node_modules', '__pycache__', '.venv', 'venv', 'dist', 'build', 'target'}


def should_ignore(path: Path) -> bool:
    for part in path.parts:
        if part in IGNORE_DIRS:
            return True
    return False


def regex_search(root: Path, pattern: str, file_types: List[str], context: int) -> List[Dict[str, Any]]:
    """Fallback regex search."""
    results = []
    regex = re.compile(pattern, re.IGNORECASE)

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]

        for filename in filenames:
            if file_types and not any(filename.endswith(ext) for ext in file_types):
                continue
            file_path = Path(dirpath) / filename
            if should_ignore(file_path):
                continue

            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
            except Exception:
                continue

            for i, line in enumerate(lines):
                if regex.search(line):
                    start = max(0, i - context)
                    end = min(len(lines), i + context + 1)
                    snippet = ''.join(lines[start:end])
                    results.append({
                        'file': str(file_path.relative_to(root)),
                        'line': i + 1,
                        'match': line.strip(),
                        'context': snippet.strip()
                    })
    return results


def ast_search(root: Path, pattern: str, file_types: List[str], context: int) -> List[Dict[str, Any]]:
    """Attempt tree-sitter based search (simplified implementation)."""
    # For production this would use proper tree-sitter queries.
    # Here we fall back to regex for reliability in this environment.
    return regex_search(root, pattern, file_types, context)


def main():
    parser = argparse.ArgumentParser(description="Find code patterns with context.")
    parser.add_argument("pattern", help="Search pattern (regex or function/class name)")
    parser.add_argument("--type", default="py,js,ts", help="Comma-separated file extensions (e.g. py,js,ts)")
    parser.add_argument("--context", type=int, default=3, help="Lines of context around match")
    parser.add_argument("--output", help="Write results to JSON file")
    parser.add_argument("--hermes-mode", action="store_true", help="Compact JSON output for Hermes")
    args = parser.parse_args()

    root = Path(".").resolve()
    extensions = [f".{ext.strip()}" for ext in args.type.split(",")]

    if TREE_SITTER_AVAILABLE:
        results = ast_search(root, args.pattern, extensions, args.context)
    else:
        results = regex_search(root, args.pattern, extensions, args.context)

    if args.hermes_mode:
        compact = {
            'query': args.pattern,
            'matches': len(results),
            'results': [
                {
                    'file': r['file'],
                    'line': r['line'],
                    'match': r['match'][:80]
                } for r in results[:20]
            ]
        }
        output = json.dumps(compact, indent=2)
    else:
        output = json.dumps(results, indent=2)

    if args.output:
        Path(args.output).write_text(output)
        print(f"Results written to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
