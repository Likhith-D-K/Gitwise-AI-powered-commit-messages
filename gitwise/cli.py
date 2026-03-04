import click
import pyperclip
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from .git import get_staged_diff, is_repo_clean, commit
from .llm import generate_commit_message
from .config import load_config

console = Console()

@click.command()
@click.option("--style", type=click.Choice(["conventional", "emoji", "simple"]), help="Commit message style")
@click.option("--provider", type=click.Choice(["openai", "anthropic", "ollama"]), help="LLM provider")
@click.option("--dry-run", is_flag=True, help="Preview message without copying or committing")
@click.option("--auto", is_flag=True, help="Auto-commit without confirmation")
@click.option("--no-copy", is_flag=True, help="Disable auto-copy to clipboard")
def main(style, provider, dry_run, auto, no_copy):
    """🧠 gitwise - AI-powered commit messages, instantly."""
    
    config = load_config()
    
    # Use flags or defaults
    selected_style = style or config["defaults"].get("style", "conventional")
    selected_provider = provider or config["defaults"].get("provider", "openai")
    
    if is_repo_clean():
        console.print("[yellow]⚠️ No staged changes found. Use `git add` to stage changes first.[/yellow]")
        return

    diff = get_staged_diff()
    if not diff:
        console.print("[red]❌ Error reading staged changes.[/red]")
        return

    # Limit diff size to avoid context window issues
    if len(diff) > 10000:
        console.print("[yellow]⚠️ Diff is too large, truncating...[/yellow]")
        diff = diff[:10000] + "\n... (truncated)"

    try:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
        ) as progress:
            progress.add_task(description=f"Generating {selected_style} message using {selected_provider}...", total=None)
            message = generate_commit_message(diff, config, selected_style, selected_provider)

        if not message:
            console.print("[red]❌ Failed to generate commit message.[/red]")
            return

        console.print(Panel(message, title="✨ Suggested Commit Message", expand=False, border_style="green"))

        if dry_run:
            return

        # Clipboard support
        if not no_copy and config["defaults"].get("auto_copy", True):
            try:
                pyperclip.copy(message)
                console.print("[dim]📋 Message copied to clipboard.[/dim]")
            except Exception:
                console.print("[dim]⚠️ Failed to copy to clipboard.[/dim]")

        # Commit logic
        if auto:
            if commit(message):
                console.print("[bold green]✅ Committed successfully![/bold green]")
            else:
                console.print("[red]❌ Commit failed.[/red]")
        else:
            if click.confirm("▶ Use this message?", default=True):
                if commit(message):
                    console.print("[bold green]✅ Committed successfully![/bold green]")
                else:
                    console.print("[red]❌ Commit failed.[/red]")
            else:
                console.print("[yellow]Aborted.[/yellow]")

    except Exception as e:
        console.print(f"[red]❌ Error: {str(e)}[/red]")

if __name__ == "__main__":
    main()
