.PHONY: data figures stats test pptx paper clean help

help:  ## このヘルプを表示
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

data:  ## 生データ → 前処理済みデータ
	python src/dataset.py --input data/raw/ --output data/processed/

figures: data  ## 論文用図表を生成
	python scripts/generate_figures.py --output results/figures/

stats: data  ## 統計解析を実行
	python scripts/run_stats.py --output results/tables/

test:  ## テストスイートを実行
	python -m pytest tests/ -v

pptx: figures  ## 進捗報告スライドを生成
	python scripts/create_presentation.py --output presentations/

paper: figures  ## 論文原稿をPDFにビルド
	cd papers && pandoc draft.md -o draft.pdf \
		--bibliography=references.bib \
		--csl=../styles/acs.csl \
		--pdf-engine=xelatex

clean:  ## 生成物を全て削除（raw/は保持）
	rm -rf data/interim/* data/processed/* results/figures/* results/tables/*
