from collections import Counter
import click
from datetime import date
from rich.console import Console
from rich.table import Table
from rich import box

from data.api import get_dogs_list
from data.constants import KEY_DOG_NAME, KEY_SEX, STATUS_SPINNER


@click.command()
@click.option("--year", default=date.today().year, nargs=1, type=int)
def stats(year):
    """Shows statistics for a specific year (default: latest available data)"""
    console = Console()

    with console.status(
        f":dog2: [bold green]Fetching statistics for {year}...", spinner=STATUS_SPINNER
    ):
        dogs_list, year_found = get_dogs_list(year)

        if year != year_found:
            console.print(
                f"[bold magenta]No data found for the year {year}, showing you stats from {year_found} instead:\n"
            )

        all_names = []
        all_sexes = []

        for dog in dogs_list:
            try:
                all_names.append(dog[KEY_DOG_NAME])
                all_sexes.append(dog[KEY_SEX])
            except KeyError:
                all_names.append(dog[KEY_DOG_NAME.lower()])
                all_sexes.append(dog[KEY_SEX.lower()])

        c_names = Counter(all_names)
        c_sexes = Counter(all_sexes)

        table = Table(
            title=f":dog2: Statistics for year {year_found} :dog:",
            title_style="bold dark_goldenrod",
            show_header=False,
            box=box.ROUNDED,
            show_lines=True,
        )
        table.add_column("Aspects", no_wrap=True, style="bold magenta")
        table.add_column("Values", no_wrap=True)

        table.add_row("Shortest name", min(all_names, key=len))
        table.add_row("Longest name", max(all_names, key=len))

        top_10 = [
            f"{name_tup[0]} ({name_tup[1]}x)" for name_tup in c_names.most_common(10)
        ]
        table.add_row("Top 10 most common names", "\n".join(top_10))

        sexes_distribution = (
            f":female_sign: female: {c_sexes['w']} \n:male_sign: male: {c_sexes['m']}"
        )
        table.add_row("Distribution of sexes", sexes_distribution)

        console.print(table)
