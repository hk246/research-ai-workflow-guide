"""プロジェクト共通のパス定義と定数。"""

from pathlib import Path

# ── パス定義 ──
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_INTERIM = PROJECT_ROOT / "data" / "interim"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
RESULTS_FIGURES = PROJECT_ROOT / "results" / "figures"
RESULTS_TABLES = PROJECT_ROOT / "results" / "tables"
PAPER_FIGURES = PROJECT_ROOT / "papers" / "figures"
STYLES = PROJECT_ROOT / "styles"

# ── 実験定数 ──
RANDOM_SEED = 42
SIGNIFICANCE_LEVEL = 0.05
FIGURE_DPI = 300

# ── 実験条件ラベル ──
CONDITIONS = {
    "SA": "処理群（触媒X 10mM, 80°C）",
    "SB": "対照群（触媒Xなし, 80°C）",
    "SC": "低温対照（触媒X 10mM, 25°C）",
}

# ── カラーパレット ──
COLORS = {
    "treatment": "#2563EB",
    "control": "#EF4444",
    "extra": "#10B981",
    "warning": "#F59E0B",
}
