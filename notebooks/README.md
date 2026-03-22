# notebooks/

探索的分析・プロトタイピング用のノートブック。
ここで試した処理が確定したら `src/` にモジュールとして移す。

## 命名規則

```
[番号].[サブ番号]-[著者]-[内容].ipynb
```

例:
- `1.0-yamada-eda-initial.ipynb` — 初回の探索的データ分析
- `2.0-yamada-feature-engineering.ipynb` — 特徴量計算の試行
- `3.0-yamada-model-comparison.ipynb` — モデル比較
- `3.1-yamada-arrhenius-analysis.ipynb` — Arrhenius解析の詳細

## AI活用のコツ

Copilot Chat でノートブックのセルを生成するとき:

```
@workspace #file:data/metadata.md
experiment_001.csv を読み込んで、
レプリケートごとの吸光度の経時変化をプロットするセルを書いて
```
