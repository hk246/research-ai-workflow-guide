# 研究開発 × AIエージェント活用ガイド

GitHub Copilot / Claude Code 等のAIコーディングエージェントと連携して、
**実験データ解析 → 図表作成 → プレゼン作成 → 論文執筆**を効率化するためのテンプレートとガイド。

## 実践Tips集（300選）

- **[研究開発 × AIエージェント 実践Tips集](docs/tips/index.html)** — 300個の具体的テクニック

プロンプト術、データ解析、統計、図表、論文執筆、プレゼン設計・自動生成、英語品質、質疑対策、デザインパターンまで網羅。

## 論文（調査報告書）

本リポジトリの背景・根拠となる調査報告書:

- [GitHub Copilot版（HTML）](docs/paper/index.html)
- [Claude Code版（HTML）](docs/paper/claude-code-version.html)

## このリポジトリの内容

1. **フォルダ構造テンプレート** — AIエージェントが理解しやすい研究プロジェクト構成
2. **copilot-instructions.md のお手本** — プロジェクト規約をAIに自動で読ませる
3. **metadata.md のお手本** — データの辞書（カラム定義・条件・既知の問題）
4. **お手本コード（コメント付き）** — AI活用のコツをコメントで解説

## フォルダ構造

```
project-root/
│
│  ★ AI設定
├── .github/
│   └── copilot-instructions.md  ← Copilot用（プロジェクト規約・用語・ルール）
│
│  ★ ビルド・環境
├── Makefile                     ← make data / make figures / make paper 等
├── requirements.txt             ← Pythonパッケージ
├── .gitignore
│
│  ★ データ層（入力→処理→出力）
├── data/
│   ├── raw/                     ← 生データ（絶対に変更しない）
│   ├── interim/                 ← 中間処理データ
│   ├── processed/               ← 最終解析データ
│   ├── external/                ← 外部データ
│   └── metadata.md              ← ★ データの説明・カラム定義・既知の問題
│
│  ★ コード層
├── notebooks/                   ← 探索・試行用（番号付き命名）
├── src/                         ← 本番モジュール
│   ├── config.py                ← パス・定数・カラーパレット
│   ├── dataset.py               ← データ読み込み・前処理
│   ├── features.py              ← 特徴量計算
│   ├── visualization.py         ← 図表生成の共通関数
│   └── modeling/                ← モデル関連
├── scripts/                     ← 実行用スクリプト
├── tests/                       ← テスト
│
│  ★ 出力層
├── results/
│   ├── figures/                 ← 生成図表
│   ├── tables/                  ← 統計結果CSV
│   └── reports/                 ← 解析レポート
├── models/                      ← 学習済みモデル
│
│  ★ 成果物層
├── presentations/               ← .pptx スライド
├── papers/
│   ├── draft.md                 ← 論文原稿（Markdown）
│   ├── figures/                 ← 論文用図（results/から厳選コピー）
│   └── references.bib           ← 参考文献（BibTeX）
│
│  ★ スタイル・ドキュメント
├── styles/
│   └── paper.mplstyle           ← matplotlib論文用スタイル
├── docs/                        ← 補足文書
└── references/                  ← データ辞書・マニュアル
```

## 使い方

1. このリポジトリを `Use this template` またはクローンしてコピー
2. `.github/copilot-instructions.md` を自分の研究に合わせて編集
3. `data/metadata.md` にデータの説明を書く
4. `data/raw/` に生データを配置
5. `pip install -r requirements.txt` で依存パッケージをインストール
6. VS Code で開き、Copilot Chat / インライン補完を活用して解析開始

## Makeコマンド一覧

```bash
make help      # ヘルプ表示
make data      # 生データ → 前処理済みデータ
make figures   # 論文用図表を生成
make stats     # 統計解析を実行
make test      # テスト実行
make pptx      # 進捗報告スライドを生成
make paper     # 論文原稿をPDFにビルド
make clean     # 生成物を削除（raw/は保持）
```

## お手本ファイルの見方

各Pythonファイルの先頭に `=== AI活用のコツ ===` セクションがあり、
**Copilot Chat への指示例**や**編集のポイント**がコメントで記載されています。

```
src/dataset.py          ← データ前処理のお手本
src/visualization.py    ← 図表生成のお手本
scripts/run_stats.py    ← 統計解析のお手本
scripts/generate_figures.py  ← 図の一括生成
scripts/create_presentation.py ← スライド自動生成
```

## 詳しい解説

`docs/paper/index.html` をブラウザで開くと、
フォルダ構造・md設計・プロンプト例・検証手法・リスクについての
調査報告書（論文形式）を読むことができます。
