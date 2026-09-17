PYTHON = python3
CONFIG = config.json

run:
	$(PYTHON) pac-man.py $(CONFIG)

install:
		pip install -r requirements.txt

debug:
	$(PYTHON) -m pdb pac-man.py $(CONFIG)

clean:
	rm -rf __pycache__ src/__pycache__ src/ui/__pycache__ src/entities/__pycache__\
	tests/__pycache__ .mypy_cache .pytest_cache

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-u\
	ntyped-defs --check-untyped-defs
