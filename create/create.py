import click
import random
from pathlib import Path

from rich.console import Console
from rich.table import Table
from rich import box

from data.api import get_dogs_list
from data.constants import KEY_BIRTHYEAR, KEY_DOG_NAME, STATUS_SPINNER
from data.image_api import create_dog_image

sex = ["m", "f"]


@click.command()
@click.option(
    "-o",
    "--output-dir",
    default="",
    nargs=1,
    type=click.Path(exists=False, file_okay=False),
)
def create(output_dir):
    """Create a new random dog with data from the latest dataset.
    Additionally you can set an output directory for a generated image of your dog.
    """

    console = Console()

    with console.status(
        ":dog2: [bold green]Creating a new dog for you...", spinner=STATUS_SPINNER
    ):
        try:
            dogs_list, _ = get_dogs_list()

            dog_names = set()
            dog_birthyears = set()

            for dog in dogs_list:
                dog_names.add(dog[KEY_DOG_NAME])
                dog_birthyears.add(dog[KEY_BIRTHYEAR])

            new_dog_name = random.choice(list(dog_names))
            new_birth_year = random.choice(list(dog_birthyears))
            new_sex = random.choice(sex)

            img_filename = create_dog_image(
                f"{new_dog_name}_{new_birth_year}", output_dir
            )

            output_file = str(Path(output_dir).absolute() / img_filename)

            table = Table(
                title="Here's your new dog! :dog:",
                title_style="bold dark_goldenrod",
                show_header=False,
                box=box.ROUNDED,
                show_lines=True,
            )
            table.add_column("Label", no_wrap=True, style="bold magenta")
            table.add_column("New Values", no_wrap=True, style="italic")

            table.add_row("Name", new_dog_name)
            table.add_row("Birth Year", new_birth_year)
            table.add_row(
                "Sex",
                f"{':female_sign:' if new_sex == 'w' else ':male_sign:'} {new_sex}",
            )
            table.add_row("Take a look at your new dog here!", output_file)

            console.print(table)
        except FileNotFoundError:
            console.print(
                f"[bold red]The specified directory '{output_dir}' can not be found. Choose a different one."
            )
        except PermissionError:
            console.print(
                f"[bold red]Your operating system doesn't allow to write to '{output_dir}'. Choose a different one."
            )
        except OSError:
            console.print(
                f"[bold red]Your operating system failed to write to directory '{output_dir}'. Choose a different one."
            )
