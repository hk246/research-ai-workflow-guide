"""dataset.py のテスト。

=== AI活用のコツ ===
■ Copilot Chat での指示例:
  「@workspace src/dataset.py のテストを追加して。
   - 正常系: CSVが正しく読み込まれるか
   - 異常系: 空ファイル、カラム不足、欠損値大量
   - 外れ値除去が正しく動くか」

■ テスト実行:
  make test  または  python -m pytest tests/ -v

■ VS Code settings.json での Copilot テスト生成設定:
  "github.copilot.chat.testGeneration.instructions": [
    { "text": "pytest使用。境界条件と欠損値のテスト必須。" }
  ]
"""

import numpy as np
import pandas as pd
import pytest

# TODO: src.dataset のテストをここに追加
#
# AI指示例:
#   「src/dataset.py の remove_outliers() のテストを書いて。
#    - 外れ値が1つある場合に正しく除去される
#    - 全データが正常範囲の場合にデータが減らない
#    - 空のDataFrameでエラーにならない」


def test_placeholder():
    """テンプレートのプレースホルダー。実際のテストに置き換えること。"""
    assert True
