#!/usr/bin/env python3
"""Heuristic Luau UI linter; not a parser, type checker or runtime test."""
from __future__ import annotations
import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    path: str
    line: int
    message: str

    def render(self) -> str:
        return f"{self.severity} {self.code} {self.path}:{self.line}: {self.message}"

def mask_comments_and_strings(source: str) -> str:
    out = list(source)
    size = len(source)
    i = 0
    def blank(start: int, end: int) -> None:
        for pos in range(start, min(end, size)):
            if out[pos] != "\n":
                out[pos] = " "
    while i < size:
        if source.startswith("--", i):
            block = re.match(r"--\[(=*)\[", source[i:])
            if block:
                opener = block.group(0)
                closer = "]" + block.group(1) + "]"
                close_at = source.find(closer, i + len(opener))
                end = size if close_at < 0 else close_at + len(closer)
            else:
                newline = source.find("\n", i)
                end = size if newline < 0 else newline
            blank(i, end)
            i = end
            continue
        if source[i] in ("'", '"', chr(96)):
            quote = source[i]
            start = i
            i += 1
            while i < size:
                if source[i] == "\\":
                    i += 2
                    continue
                if source[i] == quote:
                    i += 1
                    break
                i += 1
            blank(start, i)
            continue
        long_string = re.match(r"\[(=*)\[", source[i:])
        if long_string:
            opener = long_string.group(0)
            closer = "]" + long_string.group(1) + "]"
            close_at = source.find(closer, i + len(opener))
            end = size if close_at < 0 else close_at + len(closer)
            blank(i, end)
            i = end
            continue
        i += 1
    return "".join(out)

def mask_comments_only(source: str) -> str:
    """Blank comments but retain literals for a targeted CanvasGroup check."""
    out = list(source)
    size = len(source)
    i = 0
    while i < size:
        if source.startswith("--", i):
            block = re.match(r"--\[(=*)\[", source[i:])
            if block:
                opener = block.group(0)
                closer = "]" + block.group(1) + "]"
                close_at = source.find(closer, i + len(opener))
                end = size if close_at < 0 else close_at + len(closer)
            else:
                newline = source.find("\n", i)
                end = size if newline < 0 else newline
            for pos in range(i, end):
                if out[pos] != "\n":
                    out[pos] = " "
            i = end
        else:
            i += 1
    return "".join(out)


def line_at(source: str, offset: int) -> int:
    return source.count("\n", 0, offset) + 1

def is_ui_source(path: Path, source: str) -> bool:
    path_parts = {part.casefold() for part in path.parts}
    path_hint = bool(path_parts.intersection({"ui", "gui", "hud", "menu", "motion", "animation"}))
    path_text = str(path).replace("\\", "/").casefold()
    path_hint = path_hint or any(part in path_text for part in ("/ui/", "/gui/", "/hud/", "/menu/", "/motion/", "/animation/"))
    return path_hint or bool(re.search(
        r"\b(?:ScreenGui|PlayerGui|GuiObject|GuiButton|TextButton|ImageButton|CanvasGroup|UIListLayout|UIGridLayout|TweenService)\b",
        source))

def loop_ranges(code: str) -> list[tuple[int, int, str]]:
    """Find loop bodies while respecting nested functions, conditionals and blocks."""
    tokens = re.compile(r"\b(function|if|for|while|do|repeat|end|until)\b")
    stack: list[dict[str, int | str]] = []
    ranges: list[tuple[int, int, str]] = []
    for token in tokens.finditer(code):
        word = token.group(1)
        if word in ("for", "while"):
            stack.append({"kind": "pending_loop", "start": token.start(), "body": -1})
        elif word == "function":
            stack.append({"kind": "function", "start": token.start(), "body": token.end()})
        elif word == "if":
            stack.append({"kind": "if", "start": token.start(), "body": token.end()})
        elif word == "repeat":
            stack.append({"kind": "repeat", "start": token.start(), "body": token.end()})
        elif word == "do":
            if stack and stack[-1]["kind"] == "pending_loop":
                stack[-1]["kind"] = "loop"
                stack[-1]["body"] = token.end()
            else:
                stack.append({"kind": "do", "start": token.start(), "body": token.end()})
        elif word == "end":
            if stack:
                block = stack.pop()
                if block["kind"] == "loop":
                    ranges.append((int(block["start"]), token.start(), "while" if code[int(block["start"]):].startswith("while") else "for"))
        elif word == "until":
            if stack and stack[-1]["kind"] == "repeat":
                stack.pop()
    return sorted(ranges)


def function_ranges(code: str) -> list[tuple[int, int]]:
    """Return function spans using the same conservative block scanner as loop_ranges."""
    tokens = re.compile(r"\b(function|if|for|while|do|repeat|end|until)\b")
    stack: list[dict[str, int | str]] = []
    ranges: list[tuple[int, int]] = []
    for token in tokens.finditer(code):
        word = token.group(1)
        if word in ("for", "while"):
            stack.append({"kind": "pending_loop", "start": token.start()})
        elif word == "function":
            stack.append({"kind": "function", "start": token.start()})
        elif word in ("if", "repeat"):
            stack.append({"kind": word, "start": token.start()})
        elif word == "do":
            if stack and stack[-1]["kind"] == "pending_loop":
                stack[-1]["kind"] = "loop"
            else:
                stack.append({"kind": "do", "start": token.start()})
        elif word == "end":
            if stack:
                block = stack.pop()
                if block["kind"] == "function":
                    ranges.append((int(block["start"]), token.end()))
        elif word == "until":
            if stack and stack[-1]["kind"] == "repeat":
                stack.pop()
    return sorted(ranges)


def enclosing_function_end(ranges: list[tuple[int, int]], offset: int, fallback: int) -> int:
    """Limit a resource's cleanup search to its lexical function, including nested closures."""
    ends = [end for start, end in ranges if start < offset < end]
    return min(ends) if ends else fallback


def loop_has_exit_or_yield(body: str) -> bool:
    """Check loop-level exits without accepting return/break in nested scopes."""
    # loop_ranges includes the loop header; exclude it so the outer loop itself
    # does not make every break look like a nested-loop break.
    header = re.search(r"^\s*(?:while|for)\b.*?\bdo\b", body, re.S)
    if header:
        body = body[header.end():]
    # A yield inside a nested callback/function does not yield the enclosing loop.
    executable = list(body)
    for function_start, function_end in function_ranges(body):
        for index in range(function_start, function_end):
            if executable[index] != "\n":
                executable[index] = " "
    loop_code = "".join(executable)
    if re.search(
        r"\btask\.wait\s*\(|\b(?:Heartbeat|RenderStepped|Stepped)\s*:\s*Wait\s*\(|:\s*Wait\s*\(",
        loop_code,
    ):
        return True

    tokens = re.compile(r"\b(function|if|for|while|do|repeat|end|until|break|return)\b")
    stack: list[str] = []
    for token in tokens.finditer(body):
        word = token.group(1)
        if word in ("function", "if"):
            stack.append(word)
        elif word == "repeat":
            stack.append("repeat_loop")
        elif word in ("for", "while"):
            stack.append("pending_loop")
        elif word == "do":
            if stack and stack[-1] == "pending_loop":
                stack[-1] = "loop"
            else:
                stack.append("do")
        elif word == "end":
            if stack:
                stack.pop()
        elif word == "until":
            if stack and stack[-1] == "repeat_loop":
                stack.pop()
        elif word == "break":
            if not any(kind in stack for kind in ("loop", "pending_loop", "repeat_loop")):
                return True
        elif word == "return":
            if "function" not in stack:
                return True
    return False

def lint_source(source: str, path: str = "<memory>") -> list[Finding]:
    masked = mask_comments_and_strings(source)
    findings: list[Finding] = []
    def add(severity: str, code: str, offset: int, message: str) -> None:
        findings.append(Finding(severity, code, path, line_at(source, offset), message))

    if is_ui_source(Path(path), masked) and not re.search(r"(?m)^\s*--!strict\s*$", source[:160]):
        add("P1", "UI001", 0, "UI-related Luau should declare --!strict near the file header.")

    normalized = path.replace("\\", "/").casefold()
    segments = normalized.split("/")
    server = any(item in segments for item in ("serverscriptservice", "server", "serverscripts")) or normalized.endswith((".server.lua", ".server.luau"))
    if server and re.search(r"\bTweenService\b", masked) and re.search(r"\b(?:PlayerGui|ScreenGui|StarterGui)\b", masked):
        match = re.search(r"\bTweenService\b", masked)
        add("P1", "UI002", match.start(), "Server script appears to tween player 2D GUI; keep local UI presentation on the client.")

    for match in re.finditer(r"(?<![\w.])(?:wait|spawn|delay)\s*\(", masked):
        name = match.group(0).strip().split("(")[0]
        add("P1", "UI003", match.start(), f"Deprecated global {name}() detected; use task APIs or event-driven coordination.")

    for match in re.finditer(r"\bloadstring\s*\(", masked):
        add("P0", "SEC001", match.start(), "Dynamic code execution through loadstring is prohibited.")

    for pattern, code, message in (
        (r"\brequire\s*\(\s*\d+\s*\)", "SEC002", "Numeric asset require needs manual source review."),
        (r"\bHttpService\s*[:.]\s*(?:GetAsync|PostAsync|RequestAsync)\s*\(", "SEC003", "Outbound HTTP requires endpoint/security review."),
        (r"\bInsertService\s*:\s*LoadAsset\s*\(", "SEC004", "Runtime asset loading needs ownership/permission review."),
        (r"\b(?:getfenv|setfenv)\s*\(", "SEC005", "Environment manipulation needs manual review."),
    ):
        for match in re.finditer(pattern, masked):
            add("P2", code, match.start(), message)

    for start, end, kind in loop_ranges(masked):
        body = masked[start:end]
        header = masked[start:min(end, start + 120)]
        if kind == "while" and re.match(r"while\s+true\s+do", header):
            if not loop_has_exit_or_yield(body):
                add("P1", "UI004", start, "while true loop has no visible yield, loop-level break, or function-level return.")
        loop_source = list(body)
        comments_removed = mask_comments_only(source)[start:end]
        for literal in re.finditer(r"['\"]CanvasGroup['\"]", comments_removed):
            loop_source[literal.start():literal.end()] = list(literal.group(0))
        body_with_class = "".join(loop_source)
        creation = re.search(r"Instance\s*\.\s*new\s*\(\s*['\"]CanvasGroup['\"]\s*\)", body_with_class)
        if creation:
            add("P2", "UI005", start + creation.start(), "CanvasGroup is created inside a loop; prefer bounded reuse and profile memory/clipping.")

    scopes = function_ranges(masked)
    tween_matches = list(re.finditer(r"\bTweenService\s*:\s*Create\s*\(", masked))
    for match in tween_matches:
        assigned = re.search(r"([A-Za-z_]\w*)\s*=\s*$", masked[max(0, match.start()-80):match.start()])
        owner = assigned.group(1) if assigned else None
        scope_end = enclosing_function_end(scopes, match.start(), len(masked))
        owned = bool(owner and re.search(
            rf"\b{re.escape(owner)}\s*:\s*(?:Cancel|Destroy)\s*\(|\b(?:Trove|Maid|Janitor)\s*:\s*(?:Add|GiveTask)\s*\(\s*{re.escape(owner)}\b",
            masked[match.end():scope_end],
        ))
        if not owned:
            add("P2", "UI006", match.start(), "Tween has no matching cancellation or cleanup owner; unrelated cleanup calls do not satisfy this check.")

    connection_matches = list(re.finditer(r":\s*Connect\s*\(", masked))
    for match in connection_matches:
        prefix = masked[max(0, match.start()-100):match.start()]
        assigned = re.search(r"(?:local\s+)?([A-Za-z_]\w*)\s*=\s*[^;\n]*$", prefix)
        owner = assigned.group(1) if assigned else None
        scope_end = enclosing_function_end(scopes, match.start(), len(masked))
        owned = bool(owner and re.search(
            rf"\b{re.escape(owner)}\s*:\s*Disconnect\s*\(|\b(?:Trove|Maid|Janitor)\s*:\s*(?:Add|GiveTask)\s*\(\s*{re.escape(owner)}\b",
            masked[match.end():scope_end],
        ))
        if not owned:
            add("P2", "UI007", match.start(), "Connection has no matching Disconnect or cleanup owner; unrelated cleanup calls do not satisfy this check.")

    button = re.search(r"\b(?:TextButton|ImageButton)\b", masked)
    visual_tween = re.search(r"\bTweenService\s*:\s*Create\s*\(.*?\b(?:BackgroundColor3|TextColor3|ImageColor3|Size|UIScale)\b", masked, re.S)
    if button and visual_tween and not re.search(r"\bAutoButtonColor\s*=\s*false\b", masked):
        add("P2", "UI008", button.start(), "Custom button visual tween without explicit AutoButtonColor=false; confirm one feedback owner.")

    return sorted(findings, key=lambda item: (item.line, item.severity, item.code))

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Heuristic Roblox UI Luau linter; not a parser or Studio runtime test.")
    parser.add_argument("paths", nargs="+", help="Lua/Luau file(s) or directory(ies)")
    parser.add_argument("--strict-warnings", action="store_true", help="Return nonzero for P2 review warnings")
    args = parser.parse_args(argv)
    paths: list[Path] = []
    for value in args.paths:
        path = Path(value)
        if not path.exists():
            print(f"ERROR: path not found: {path}", file=sys.stderr)
            return 2
        if path.is_file() and path.suffix.lower() in (".lua", ".luau"):
            paths.append(path)
        elif path.is_dir():
            paths.extend(p for p in sorted(path.rglob("*")) if p.is_file() and p.suffix.lower() in (".lua", ".luau"))
    paths = sorted(set(paths))
    if not paths:
        print("ERROR: no .lua or .luau files found", file=sys.stderr)
        return 2
    findings = []
    for path in paths:
        try:
            findings.extend(lint_source(path.read_text(encoding="utf-8"), str(path)))
        except UnicodeDecodeError:
            findings.append(Finding("P1", "IO001", str(path), 1, "Source is not valid UTF-8."))
    for finding in findings:
        print(finding.render())
    blocking = [f for f in findings if f.severity in ("P0", "P1")]
    warnings = [f for f in findings if f.severity == "P2"]
    print(f"Summary: {len(paths)} file(s), {len(blocking)} blocking finding(s), {len(warnings)} review warning(s).")
    if blocking or (args.strict_warnings and warnings):
        return 1
    print("OK: no blocking Roblox UI lint findings.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
