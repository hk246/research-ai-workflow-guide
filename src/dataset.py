"""データ読み込み・前処理モジュール。

=== AI活用のコツ ===
このファイルは data/raw/ のCSVを読み込み、クリーニングして
data/processed/ に保存するためのモジュールです。

■ Copilot Chat での指示例:
  「@workspace #file:data/metadata.md
   experiment_001.csv を読み込んで前処理する関数を
   src/dataset.py に追加して」

■ インライン補完のコツ:
  関数名を書き始めると Copilot が中身を提案します。
  提案を受け入れる → Tab キー
  次の候補を見る   → Alt + ] (Windows)

■ 編集のポイント:
  1. 新しい実験データが増えたら load_experiment() にパターンを追加
  2. 外れ値の基準は config.py で定数化するとよい
  3. metadata.md の「既知の問題」に書いたことをここで処理する
"""

from pathlib import Path

import pandas as pd
import numpy as np

from src.config import DATA_RAW, DATA_PROCESSED, RANDOM_SEED

np.random.seed(RANDOM_SEED)


def load_experiment(filename: str) -> pd.DataFrame:
    """生データCSVを読み込んで基本的なクリーニングを行う。

    Args:
        filename: data/raw/ 内のCSVファイル名

    Returns:
        クリーニング済みのDataFrame

    AI指示例:
        「この関数に experiment_003.csv（温度シリーズ）の
         読み込みパターンを追加して。
         condition_id カラムで温度条件を識別する。」
    """
    filepath = DATA_RAW / filename
    df = pd.read_csv(filepath)

    # --- 基本クリーニング ---
    # 欠損値を確認
    n_missing = df.isna().sum().sum()
    if n_missing > 0:
        print(f"  警告: {filename} に {n_missing} 個の欠損値あり")

    # カラム名をsnake_caseに統一（もし必要なら）
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    return df


def remove_outliers(
    df: pd.DataFrame,
    column: str,
    n_sd: float = 3.0,
) -> pd.DataFrame:
    """指定カラムの外れ値を除去する（平均±n_sd × 標準偏差）。

    AI指示例:
        「この関数をIQR法に変更して。
         Q1 - 1.5*IQR 未満、Q3 + 1.5*IQR 超を外れ値とする。」
    """
    mean = df[column].mean()
    std = df[column].std()
    lower = mean - n_sd * std
    upper = mean + n_sd * std

    n_before = len(df)
    df_clean = df[(df[column] >= lower) & (df[column] <= upper)].copy()
    n_removed = n_before - len(df_clean)

    if n_removed > 0:
        print(f"  外れ値除去: {column} から {n_removed} 行を除去")

    return df_clean


def process_and_save(
    filename: str,
    output_prefix: str | None = None,
) -> pd.DataFrame:
    """読み込み→クリーニング→保存の一連の処理。

    AI指示例:
        「experiment_001.csv と experiment_002.csv を読み込んで
         結合し、group カラム（SA/SB）を追加して
         processed/ に保存する関数を書いて」
    """
    from datetime import date

    df = load_experiment(filename)
    df = remove_outliers(df, "absorbance_450")

    # 保存
    if output_prefix is None:
        output_prefix = date.today().isoformat()

    stem = Path(filename).stem
    output_path = DATA_PROCESSED / f"{output_prefix}_{stem}_processed.csv"
    df.to_csv(output_path, index=False)
    print(f"  保存: {output_path}")

    return df


# --- メイン実行 ---
if __name__ == "__main__":
    """
    コマンドラインから実行: python src/dataset.py
    または: make data

    AI指示例:
        「argparseを追加して --input と --output を
         コマンドライン引数で指定できるようにして」
    """
    import argparse

    parser = argparse.ArgumentParser(description="データ前処理")
    parser.add_argument("--input", default="data/raw/", help="入力ディレクトリ")
    parser.add_argument("--output", default="data/processed/", help="出力ディレクトリ")
    args = parser.parse_args()

    # raw/ 内の全CSVを処理
    raw_dir = Path(args.input)
    for csv_file in sorted(raw_dir.glob("*.csv")):
        print(f"処理中: {csv_file.name}")
        process_and_save(csv_file.name)

    print("完了")
