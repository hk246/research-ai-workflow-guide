"""図表生成の共通関数。

=== AI活用のコツ ===
■ Copilot Chat での指示例:
  「@workspace #file:styles/paper.mplstyle
   処理群と対照群の箱ひげ図を作る関数を追加して。
   カラーは config.py の COLORS を使って。」

■ 編集のポイント:
  1. 新しい図が必要になったら、この中に関数を追加する
  2. config.py の COLORS / FIGURE_DPI を参照して統一感を保つ
  3. スタイルは plt.style.use() で paper.mplstyle を適用
  4. 図は必ず results/figures/ に保存する
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

from src.config import (
    COLORS,
    FIGURE_DPI,
    RESULTS_FIGURES,
    STYLES,
)


def setup_style() -> None:
    """論文用スタイルを適用する。全ての図の前に呼ぶ。"""
    style_path = STYLES / "paper.mplstyle"
    if style_path.exists():
        plt.style.use(str(style_path))


def plot_boxplot_comparison(
    df: pd.DataFrame,
    value_col: str,
    group_col: str,
    ylabel: str,
    filename: str,
    p_value: float | None = None,
    effect_size: float | None = None,
) -> None:
    """2群比較の箱ひげ図を作成して保存する。

    AI指示例:
        「この関数にバイオリンプロットのオプションを追加して。
         violin=True のときバイオリンプロット、
         False のとき箱ひげ図にする。」

        「3群以上の比較にも対応できるよう拡張して。
         各群間に有意差の括弧線（significance bracket）を表示。」
    """
    setup_style()

    fig, ax = plt.subplots(figsize=(4, 5))

    groups = df[group_col].unique()
    data = [df[df[group_col] == g][value_col].values for g in groups]
    colors = [COLORS.get("treatment", "#2563EB"),
              COLORS.get("control", "#EF4444")]

    bp = ax.boxplot(data, labels=groups, patch_artist=True, widths=0.5)
    for patch, color in zip(bp["boxes"], colors[:len(groups)]):
        patch.set_facecolor(color)
        patch.set_alpha(0.6)

    ax.set_ylabel(ylabel)

    # p値と効果量のアノテーション
    if p_value is not None:
        p_text = f"p = {p_value:.4f}" if p_value >= 0.001 else "p < 0.001"
        if effect_size is not None:
            p_text += f"\nCohen's d = {effect_size:.2f}"
        ax.annotate(
            p_text,
            xy=(0.95, 0.95),
            xycoords="axes fraction",
            ha="right", va="top",
            fontsize=9,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8),
        )

    fig.tight_layout()
    output = RESULTS_FIGURES / filename
    fig.savefig(output, dpi=FIGURE_DPI)
    plt.close(fig)
    print(f"  図を保存: {output}")


def plot_arrhenius(
    temperatures_k: np.ndarray,
    k_obs: np.ndarray,
    filename: str,
    ea_kj: float | None = None,
    r_squared: float | None = None,
) -> None:
    """Arrheniusプロットを作成して保存する。

    AI指示例:
        「この関数に95%信頼区間のバンドを追加して。
         scipy.stats.linregress の stderr を使って。」
    """
    setup_style()

    fig, ax = plt.subplots(figsize=(6, 4.5))

    inv_t = 1.0 / temperatures_k
    ln_k = np.log(k_obs)

    ax.scatter(inv_t, ln_k, color=COLORS["treatment"], s=50, zorder=5)

    # 回帰直線
    coeffs = np.polyfit(inv_t, ln_k, 1)
    x_fit = np.linspace(inv_t.min() * 0.98, inv_t.max() * 1.02, 100)
    y_fit = np.polyval(coeffs, x_fit)
    ax.plot(x_fit, y_fit, color=COLORS["treatment"], linewidth=1.5, alpha=0.7)

    ax.set_xlabel("1/T (K⁻¹)")
    ax.set_ylabel("ln(k_obs)")

    # Ea と R² のアノテーション
    if ea_kj is not None:
        annotation = f"Ea = {ea_kj:.1f} kJ/mol"
        if r_squared is not None:
            annotation += f"\nR² = {r_squared:.4f}"
        ax.annotate(
            annotation,
            xy=(0.05, 0.05),
            xycoords="axes fraction",
            ha="left", va="bottom",
            fontsize=10,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8),
        )

    fig.tight_layout()
    output = RESULTS_FIGURES / filename
    fig.savefig(output, dpi=FIGURE_DPI)
    plt.close(fig)
    print(f"  図を保存: {output}")
