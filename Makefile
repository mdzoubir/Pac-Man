PYTHON = python3
CONFIG = config.json

install:
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(PYTHON) pac-man.py $(CONFIG)

debug:
	$(PYTHON) -m pdb pac-man.py $(CONFIG)

clean:
	find . -type d \( -name .git -o -name '.venv*' -o -name venv \) -prune -o -name __pycache__ -type d -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache build dist

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

test:
	$(PYTHON) -m unittest discover -s tests -v

build:
	$(PYTHON) -m PyInstaller --noconfirm build.spec

.PHONY: install run debug clean lint lint-strict test build
