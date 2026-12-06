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
	rm -rf .mypy_cache .pytest_cache dist release build pacman-linux.zip

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

build:
	$(PYTHON) -m PyInstaller --clean --noconfirm pacman.spec

package: build
	rm -rf release pacman-linux.zip
	mkdir release
	cp dist/pacman config.json INSTRUCTIONS.txt release/
	cd release && zip -r ../pacman-linux.zip .

.PHONY: install run debug clean lint build package