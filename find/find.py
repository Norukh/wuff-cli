import click

from data.api import get_dogs_list
from data.constants import KEY_BIRTHYEAR, KEY_DOG_NAME, KEY_SEX, STATUS_SPINNER

from rich.console import Console
from rich.table import Table
from rich import box


@click.command()
@click.argument("name")
def find(name):
    """Find a dog by a given name"""
    console = Console()

    with console.status(
        f":dog2: [bold green]Finding dogs named '{name}'...", spinner=STATUS_SPINNER
    ):
        dogs_list, _ = get_dogs_list()

        table = Table(
            title_style="bold dark_goldenrod",
            show_header=True,
            header_style="bold magenta",
            box=box.ROUNDED,
        )
        table.add_column("Name", no_wrap=True)
        table.add_column("Birth Year", justify="right")
        table.add_column("Sex", justify="right")

        dog_counter = 0
        for dog in dogs_list:
            if dog[KEY_DOG_NAME] == name:
                dog_counter += 1
                table.add_row(
                    dog[KEY_DOG_NAME],
                    dog[KEY_BIRTHYEAR],
                    f"{dog[KEY_SEX]}"
                    + f"{':female_sign:' if dog[KEY_SEX] == 'w' else ':male_sign:'}",
                )

        table.title = f":dog2: {dog_counter} {'Dogs' if dog_counter > 1 else 'Dog'} named '{name}'"

        if table.row_count > 0:
            console.print(table)
        else:
            console.print(f"[bold magenta]No dogs named '{name}' found :cry:")
