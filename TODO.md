[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

* search for dogs using a given name
* perform data analysis based on the entire data set
* make up new dogs

* different approaches possible for cli 

General requirements
* Don't harcode the urls to the data, use provided api to get data for given year, use data latest available year per default
* Handle errors in appropriate way
* show appropriate --help output 
* don't copy and paste code

* use requests.splitlines() to return values as array
* csv.DictReader for easy access to the data, do not specify "fieldnames"

* run mypy on the code and make sure that type checking succeeds
* make sure that all the functions are fully type annotated

* use click library https://click.palletsprojects.com/en/8.0.x/ instead of argparse

* run project with black https://black.readthedocs.io/en/latest/ and flake8 https://flake8.pycqa.org/en/latest/$

* "rich" https://rich.readthedocs.io/en/latest/ library for beautifying the cli output

https://python-poetry.org/

* writing tests with pytest https://docs.pytest.org/en/6.2.x/

