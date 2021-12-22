import click
from create.create import create

from find.find import find
from stats.stats import stats

@click.group()
def wuff_cli():
    """Wuff client

       Search for dogs, show stats and create new dogs based on the open data of registered dogs in the city of Zurich. 
    """

if __name__ == "__main__":
    wuff_cli.add_command(find)
    wuff_cli.add_command(stats)
    wuff_cli.add_command(create)
    wuff_cli()