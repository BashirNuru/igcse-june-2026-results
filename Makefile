PDF_AG ?= data/raw/763967-cambridge-igcse-results-statistics-june-2026.pdf
PDF_91 ?= data/raw/763968-cambridge-igcse-9-1-results-statistics-june-2026.pdf

.PHONY: all dataset figures notebook clean

all: dataset figures notebook

dataset:
	python src/extract.py $(PDF_AG) $(PDF_91)

figures:
	python src/analysis.py

notebook:
	cd notebooks && jupyter nbconvert --to notebook --execute --inplace analysis.ipynb

clean:
	rm -f data/processed/*.csv reports/tables/*.csv reports/figures/*.png
