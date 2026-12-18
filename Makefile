.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1562 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1562 demo
grafico:
	./bin/ara1562 grafico assets/grafico.svg
serve:
	./bin/ara1562 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1562 grafico /tmp/ara1562-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1562-grafico-check.svg
	./bin/ara1562 demo > /dev/null
	./bin/ara1562 track exemplo/faturas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
