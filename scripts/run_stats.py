"""統計解析を実行するスクリプト。

=== AI活用のコツ ===
■ 使い方:
  make stats  または  python scripts/run_stats.py

■ Copilot Chat での指示例:
  「@workspace #file:data/metadata.md
   SA群とSB群のk_obsについて、
   仮定確認→t検定→効果量算出の一連の処理を書いて。
   結果は results/tables/ にCSVで保存。」

■ 編集のポイント:
  1. 新しい検定が必要になったらこのスクリプトに追加
  2. 仮定確認（正規性・等分散性）を必ず含める
  3. p値だけでなく効果量と信頼区間を出力する
"""

import argparse
from pathlib import Path

import pandas as pd
import numpy as np
from scipy import stats

from src.config import RESULTS_TABLES, SIGNIFICANCE_LEVEL, RANDOM_SEED

np.random.seed(RANDOM_SEED)


def check_assumptions(group_a: np.ndarray, group_b: np.ndarray) -> dict:
    """統計検定の仮定を確認する。

    AI指示例:
        「この関数にQ-Qプロットの生成も追加して。
         results/figures/ に保存する。」
    """
    # 正規性検定（Shapiro-Wilk）
    stat_a, p_norm_a = stats.shapiro(group_a)
    stat_b, p_norm_b = stats.shapiro(group_b)

    # 等分散性検定（Levene）
    stat_lev, p_levene = stats.levene(group_a, group_b)

    normality_ok = p_norm_a > SIGNIFICANCE_LEVEL and p_norm_b > SIGNIFICANCE_LEVEL
    equal_var_ok = p_levene > SIGNIFICANCE_LEVEL

    results = {
        "normality_a_p": p_norm_a,
        "normality_b_p": p_norm_b,
        "normality_ok": normality_ok,
        "levene_p": p_levene,
        "equal_variance_ok": equal_var_ok,
    }

    print(f"  正規性 A: p={p_norm_a:.4f} {'OK' if p_norm_a > 0.05 else 'NG'}")
    print(f"  正規性 B: p={p_norm_b:.4f} {'OK' if p_norm_b > 0.05 else 'NG'}")
    print(f"  等分散:   p={p_levene:.4f} {'OK' if equal_var_ok else 'NG'}")

    return results


def cohens_d(group_a: np.ndarray, group_b: np.ndarray) -> float:
    """Cohen's d（効果量）を算出する。"""
    n_a, n_b = len(group_a), len(group_b)
    pooled_std = np.sqrt(
        ((n_a - 1) * group_a.std(ddof=1) ** 2 + (n_b - 1) * group_b.std(ddof=1) ** 2)
        / (n_a + n_b - 2)
    )
    return (group_a.mean() - group_b.mean()) / pooled_std


def run_comparison(
    group_a: np.ndarray,
    group_b: np.ndarray,
    label_a: str = "SA",
    label_b: str = "SB",
) -> pd.DataFrame:
    """2群比較の統計検定を実行する。

    AI指示例:
        「この関数を3群以上の比較にも対応させて。
         一元配置ANOVAとTukey HSD事後検定を追加。」
    """
    print(f"\n=== {label_a} vs {label_b} ===")

    # 仮定確認
    assumptions = check_assumptions(group_a, group_b)

    # 検定の選択
    if assumptions["normality_ok"]:
        # パラメトリック: Welch t検定
        stat, p_value = stats.ttest_ind(group_a, group_b, equal_var=False)
        test_name = "Welch t-test"
    else:
        # ノンパラメトリック: Mann-Whitney U検定
        stat, p_value = stats.mannwhitneyu(group_a, group_b, alternative="two-sided")
        test_name = "Mann-Whitney U"

    d = cohens_d(group_a, group_b)

    print(f"  検定: {test_name}")
    print(f"  統計量: {stat:.4f}")
    print(f"  p値: {p_value:.6f}")
    print(f"  効果量 (Cohen's d): {d:.3f}")
    print(f"  判定: {'有意差あり' if p_value < SIGNIFICANCE_LEVEL else '有意差なし'}")

    # 結果をDataFrameにまとめる
    result = pd.DataFrame([{
        "comparison": f"{label_a}_vs_{label_b}",
        "test": test_name,
        "n_a": len(group_a),
        "n_b": len(group_b),
        "mean_a": group_a.mean(),
        "mean_b": group_b.mean(),
        "sd_a": group_a.std(ddof=1),
        "sd_b": group_b.std(ddof=1),
        "statistic": stat,
        "p_value": p_value,
        "cohens_d": d,
        "significant": p_value < SIGNIFICANCE_LEVEL,
        **{f"assumption_{k}": v for k, v in assumptions.items()},
    }])

    return result


def main(output_dir: str = "results/tables/") -> None:
    """全ての統計解析を実行する。"""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    print("=== 統計解析開始 ===")

    # TODO: data/processed/ からデータを読み込んで解析を実行
    #
    # AI指示例:
    #   「data/processed/ の最新の処理済みデータを読み込み、
    #    SA群とSB群のk_obsで run_comparison() を実行して。
    #    結果を results/tables/sa_vs_sb_stats.csv に保存。」
    print("  (TODO) データ読み込みと解析実行")

    print("=== 統計解析完了 ===")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="統計解析を実行")
    parser.add_argument("--output", default="results/tables/")
    args = parser.parse_args()
    main(args.output)
