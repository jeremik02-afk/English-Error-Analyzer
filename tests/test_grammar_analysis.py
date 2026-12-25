from pathlib import Path
import pandas as pd
import pytest
from grammar_analysis import compare_categories, validate_data, FOCUS

@pytest.fixture
def data():
    return pd.read_csv(Path(__file__).resolve().parents[1] / 'data' / 'grammar_errors.csv')

def test_comparison(data):
    original = data.copy(deep=True)
    result = compare_categories(data)
    assert set(result.error_code) == set(FOCUS)
    assert len(result) == 6
    assert result.FCE_pct.is_monotonic_decreasing
    pd.testing.assert_series_equal(result.gap_pp, (result.NUCLE_pct - result.FCE_pct).round(2), check_names=False)
    pd.testing.assert_frame_equal(data, original)

@pytest.mark.parametrize('kind', ['columns', 'duplicate', 'missing', 'range', 'distribution', 'focus', 'text', 'rows'])
def test_invalid_data(data, kind):
    if kind == 'columns':
        data = data.drop(columns='category')
    elif kind == 'duplicate':
        data.loc[1, 'error_code'] = data.loc[0, 'error_code']
    elif kind == 'missing':
        data.loc[0, 'category'] = None
    elif kind == 'range':
        data.loc[0, 'FCE_pct'] = 101
    elif kind == 'distribution':
        data['FCE_pct'] = 0
    elif kind == 'focus':
        data.loc[data.error_code == 'DET', 'error_code'] = 'UNKNOWN'
    elif kind == 'text':
        data['FCE_pct'] = 'invalid'
    elif kind == 'rows':
        data = data.iloc[:-1]
    with pytest.raises(ValueError):
        validate_data(data)
