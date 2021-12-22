import rich
from rich.console import Console
from rich.table import Table

console = Console()

def print(*objects):
    rich.print(objects)

def print_table(data):
    table = Table(show_header=True, header_style="bold magenta")
    for column in data.keys(0):
        table.add_column(column)

    for row in data[1:]:
        table.add_row( )

    console.print(table)
