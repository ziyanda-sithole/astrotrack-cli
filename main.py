from datetime import datetime, timedelta
from rich.console import Console
from rich.table import Table

# Import the modules we just built
from src.client import AstroClient
from src.processor import AstroProcessor

def main():
    console = Console()
    console.print("\n[bold blue]🚀 Initiating AstroTrack CLI...[/bold blue]")

    # Set dates for today and tomorrow
    today = datetime.now().strftime("%Y-%m-%d")
    tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

    # 1. Fetch Data
    client = AstroClient()
    with console.status("[bold green]Fetching data from NASA API..."):
        raw_data = client.fetch_neos(today, tomorrow)

    if not raw_data:
        console.print("[bold red]Failed to retrieve data. Exiting.[/bold red]")
        return

    # 2. Process Data
    processor = AstroProcessor()
    clean_data = processor.process_neos(raw_data)

    # 3. Display Data using Rich
    table = Table(title=f"Near-Earth Objects ({today} to {tomorrow})")
    
    table.add_column("Date", style="cyan")
    table.add_column("Name", style="magenta")
    table.add_column("Max Diameter (km)", justify="right")
    table.add_column("Miss Distance (km)", justify="right")
    table.add_column("Hazardous", justify="center")

    for neo in clean_data:
        # Highlight hazardous asteroids in red
        hazard_status = "[bold red]YES[/bold red]" if neo["Hazardous"] else "[green]NO[/green]"
        
        table.add_row(
            neo["Date"],
            neo["Name"],
            str(neo["Diameter (km)"]),
            f"{neo['Miss Distance (km)']:,}", # Adds commas to large numbers
            hazard_status
        )

    console.print(table)

if __name__ == "__main__":
    main()