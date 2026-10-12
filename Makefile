.PHONY: install run test verify

install:
	pip install -r requirements.txt

run:
	streamlit run app.py

test:
	pytest

verify:
	python scripts/verify_setup.py
