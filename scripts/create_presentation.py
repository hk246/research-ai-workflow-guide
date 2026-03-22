"""プレゼンテーション（.pptx）を自動生成するスクリプト。

=== AI活用のコツ ===
■ 使い方:
  make pptx  または  python scripts/create_presentation.py

■ Copilot Chat での指示例:
  「@workspace results/figures/ にある図を使って
   研究進捗報告スライドを作るコードを書いて。
   python-pptx を使用。ネイビー×ホワイト基調。」

■ 編集のポイント:
  1. results/figures/ の図をスライドに挿入する
  2. 新しい結果が出たらスライドを追加
  3. テンプレートスライドのレイアウトを固定しておくと楽
"""

import argparse
from pathlib import Path
from datetime import date


def main(output_dir: str = "presentations/") -> None:
    """進捗報告スライドを生成する。"""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    output_file = out / f"progress_{date.today().isoformat()}.pptx"

    print("=== スライド生成開始 ===")

    # TODO: python-pptx でスライドを生成
    #
    # AI指示例:
    #   「python-pptx で以下のスライドを作って:
    #    1. タイトル「触媒Xの温度依存性評価 - 進捗報告」
    #    2. 研究目的（3行）
    #    3. 実験方法の概要
    #    4. 結果1: results/figures/fig1_boxplot.png を挿入
    #    5. 結果2: results/figures/fig2_arrhenius.png を挿入
    #    6. 考察と今後の計画
    #    ネイビー(#1E2761)×ホワイト基調、Arial フォント」
    print(f"  (TODO) スライド生成 → {output_file}")

    print("=== スライド生成完了 ===")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="プレゼンスライドを生成")
    parser.add_argument("--output", default="presentations/")
    args = parser.parse_args()
    main(args.output)
