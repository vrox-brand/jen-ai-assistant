"""Small offline demos for Jen's school showcase."""
from pathlib import Path
import webbrowser

from capabilities import ExecutorContext, ToolResult

SCHOOL_WEBSITE = "https://opjsa.onrender.com"
SHOWCASE_PAGE = Path(__file__).resolve().parents[1] / "showcase" / "index.html"

def open_school_site(ctx: ExecutorContext) -> ToolResult:
    if ctx.dry_run:
        return ToolResult(True, f"Would open the school project at {SCHOOL_WEBSITE}.")
    try:
        webbrowser.open(SCHOOL_WEBSITE)
        return ToolResult(True, "Opening the school website.")
    except Exception:
        return ToolResult(False, "I couldn't open the school website.", speak=True)

def open_showcase(ctx: ExecutorContext) -> ToolResult:
    if ctx.dry_run:
        return ToolResult(True, "Would open the offline games and puzzles page.")
    if not SHOWCASE_PAGE.is_file():
        return ToolResult(False, "The offline games and puzzles page is missing.", speak=True)
    try:
        webbrowser.open(SHOWCASE_PAGE.resolve().as_uri())
        return ToolResult(True, "Opening the offline games and puzzles.")
    except Exception:
        return ToolResult(False, "I couldn't open the games and puzzles page.", speak=True)
