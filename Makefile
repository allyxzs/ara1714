.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src bin/ara1714
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1714 demo
grafico:
	./bin/ara1714 grafico assets/grafico.svg
serve:
	./bin/ara1714 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1714 grafico /tmp/ara1714-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1714-grafico-check.svg
	./bin/ara1714 demo > /dev/null
	./bin/ara1714 notebook exemplo/treino.json > /dev/null
	./bin/ara1714 plates 119 > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
