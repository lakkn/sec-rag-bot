SHELL := /bin/bash
.ONESHELL:

VENV := .venv
PY := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

setup:
	python3 -m venv $(VENV)
	$(PIP) install -U pip
	$(PIP) install -r requirements.txt

run:
	$(VENV)/bin/streamlit run app/main.py

test:
	$(VENV)/bin/pytest -q

fmt:
	$(VENV)/bin/ruff check --fix .
	$(VENV)/bin/black .


