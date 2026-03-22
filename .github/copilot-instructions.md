# 研究プロジェクト: 触媒Xの温度依存性評価

## プロジェクト概要
高温環境下における触媒Xの反応速度への影響を、UV-Vis分光光度法と速度論的解析により定量的に評価する。

## 重要コマンド
- `make data` — 生データから前処理済みデータを生成
- `make figures` — 論文用図表を results/figures/ に出力
- `make stats` — Rで統計解析を実行
- `make test` — pytest実行
- `make pptx` — 進捗報告スライドを生成
- `make paper` — 論文原稿をPDFにビルド（pandoc使用）

## データ規約
- data/raw/ は絶対に変更しない（原本保持の原則）
- processed/ への保存時はISO日付プレフィックスをつける
  例: 2026-03-22_cleaned_kinetics.csv
- カラム名: snake_case、単位は括弧表記
  例: time_s, temperature_c, absorbance_au, concentration_um
- CSV: UTF-8, カンマ区切り, ヘッダー行あり
- 欠損値は空文字（"" ）ではなく NA と記載

## コーディング規約
- Python 3.11+, 型ヒント必須
- データ処理: pandas（表形式）, xarray（多次元）
- 図表: matplotlib + styles/paper.mplstyle
- 統計: scipy.stats, statsmodels
- 乱数シード: 全ての確率的処理で seed=42
- 日本語コメントで処理の意図を記載

## 統計解析ルール
- 検定の前に必ず仮定を確認（正規性: Shapiro-Wilk, 等分散: Levene）
- p値だけでなく効果量（Cohen's d, η²等）を必ず報告
- 有意水準は α=0.05 を標準とする
- 多重比較が必要な場合は Tukey HSD or Bonferroni補正を適用
- 結果の解釈に過大な主張を含めない

## 図表ルール
- 出版品質: 300 DPI以上, ベクター形式（PDF）推奨
- カラーパレット: 処理群=#2563EB, 対照群=#EF4444, 追加群=#10B981
- フォント: Arial, 軸ラベル12pt, 目盛り10pt, 凡例10pt
- エラーバー: 標準誤差（SEM）を使用
- パネル図: (a), (b) ラベルを左上に太字14ptで表示

## プレゼン資料ルール
- results/figures/ の既存図を使用（新規作成しない）
- ネイビー(#1E2761) × ホワイト基調
- 1スライドに伝えたいことは1つだけ
- 出力先: presentations/

## 論文執筆ルール
- papers/draft.md をMarkdownで執筆 → pandocでPDF変換
- IMRaD構造（Introduction, Methods, Results, and Discussion）
- 参考文献: papers/references.bib（BibTeX形式）
- 図は papers/figures/ にコピーして使用
- 英語論文の場合: 受動態基本、過去形、学術的語彙

## 用語定義
- SA: 処理群（触媒X 10 mM, 80°C）
- SB: 対照群（触媒Xなし, 80°C）
- SC: 低温対照（触媒X 10 mM, 25°C）
- k_obs: 観測される擬一次速度定数（s⁻¹）
- t_half: 半減期（min）
- Ea: 活性化エネルギー（kJ/mol）

## ファイル構造メモ
- src/dataset.py → データ読み込みと前処理
- src/features.py → 特徴量計算（速度定数算出等）
- src/visualization.py → 論文用図表生成の共通関数
- notebooks/ は探索専用。成果物は必ず src/ に移す
