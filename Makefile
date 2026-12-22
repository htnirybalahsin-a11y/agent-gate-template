PYTHON ?= python

.PHONY: check
check:
	$(PYTHON) scripts/check.py
