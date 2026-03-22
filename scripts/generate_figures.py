"""論文用図表を一括生成するスクリプト。

=== AI活用のコツ ===
■ 使い方:
  make figures  または  python scripts/generate_figures.py

■ 新しい図を追加する手順:
  1. src/visualization.py に描画関数を追加
  2. このスクリプトの main() から呼び出す
  3. make figures で再生成

■ Copilot Chat での指示例:
  「@workspace Figure 3 用に、温度ごとの吸光度経時変化を
   4パネルで表示する関数を visualization.py に追加し、
   このスクリプトから呼び出すコードも書いて」
"""

import argparse
from pathlib import Path


def main(output_dir: str = "results/figures/") -> None:
    """全ての論文用図表を生成する。"""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    print("=== 図表生成開始 ===")

    # --- Figure 1: 群間比較の箱ひげ図 ---
    # TODO: データ読み込みと統計検定を実行し、
    #       visualization.plot_boxplot_comparison() を呼ぶ
    #
    # AI指示例:
    #   「data/processed/ の処理済みデータを読み込んで
    #    SA群とSB群のk_obsの箱ひげ図を生成するコードを書いて。
    #    t検定も実行してp値と効果量を図に表示。」
    print("  Figure 1: (TODO) 群間比較の箱ひげ図")

    # --- Figure 2: Arrheniusプロット ---
    # TODO: 温度シリーズデータからArrhenius解析を行い、
    #       visualization.plot_arrhenius() を呼ぶ
    #
    # AI指示例:
    #   「experiment_003.csv の温度シリーズデータから
    #    各温度のk_obsを算出し、Arrheniusプロットを作成して。
    #    活性化エネルギーEaも計算して図にアノテーション。」
    print("  Figure 2: (TODO) Arrheniusプロット")

    print("=== 図表生成完了 ===")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="論文用図表を生成")
    parser.add_argument("--output", default="results/figures/")
    args = parser.parse_args()
    main(args.output)
