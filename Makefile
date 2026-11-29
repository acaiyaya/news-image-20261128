.PHONY: build
build:
	node render.mjs && python3 optimize.py
