"""Validation and comparison of published grammar error distributions."""
import pandas as pd

FOCUS = ['DET', 'PREP', 'VERB:TENSE', 'NOUN:NUM', 'VERB:FORM', 'VERB:SVA']
REQUIRED = ['error_code', 'category', 'FCE_pct', 'NUCLE_pct']
PERCENTAGES = ['FCE_pct', 'NUCLE_pct']


def validate_data(df):
    """Reject malformed aggregate data before analysis."""
    if list(df.columns) != REQUIRED:
        raise ValueError('Unexpected columns')
    if len(df) != 25 or not df.error_code.is_unique:
        raise ValueError('Invalid category records')
    if df.isna().any().any():
        raise ValueError('Missing values')
    for column in PERCENTAGES:
        if not pd.api.types.is_numeric_dtype(df[column]) or not df[column].between(0, 100).all():
            raise ValueError('Invalid percentages')
    if not (df[PERCENTAGES].sum().sub(100).abs() <= 0.15).all():
        raise ValueError('Invalid distribution')
    if not set(FOCUS).issubset(df.error_code):
        raise ValueError('Missing focus categories')


def compare_categories(df):
    """Return six selected categories ranked by FCE share."""
    validate_data(df)
    focus = df[df.error_code.isin(FOCUS)].copy()
    focus['gap_pp'] = (focus.NUCLE_pct - focus.FCE_pct).round(2)
    return focus.sort_values('FCE_pct', ascending=False)
