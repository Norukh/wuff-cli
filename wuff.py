from json.decoder import JSONDecodeError
import click
import requests
from requests.models import HTTPError
from create.create import create
from rich.console import Console
from find.find import find
from stats.stats import stats


@click.group()
def wuff_cli():
    """Wuff client
    Search for dogs, show stats and create new dogs based on the open data
    of registered dogs in the city of Zurich.
    """


if __name__ == "__main__":
    console = Console()
    try:
        wuff_cli.add_command(find)
        wuff_cli.add_command(stats)
        wuff_cli.add_command(create)
        wuff_cli()
    except HTTPError as e:
        console.print(
            "[bold red]A HTTP Error has occured while trying to"
            + "access the data on the server"
            + f"(Status code {e.response.status_code})"
        )
    except (KeyError, JSONDecodeError):
        console.print(
            "[bold red]A problem has occured while parsing the"
            + " data from the server... "
        )
    except requests.Timeout:
        console.print(
            "[bold red]The request to the server timed out, try" + " again later..."
        )
    except requests.ConnectionError:
        console.print(
            "[bold red]There is a connection error to the server."
            + "Please check your internet connection."
        )
