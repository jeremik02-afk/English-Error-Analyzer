"""Compare published error distributions in two English learner corpora."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data' / 'grammar_errors.csv'
OUT = ROOT / 'output'
FOCUS = ['DET', 'PREP', 'VERB:TENSE', 'NOUN:NUM', 'VERB:FORM', 'VERB:SVA']

def validate(df):
    """Raise ValueError for invalid source data, even under Python -O."""
    required = ['error_code', 'category', 'FCE_pct', 'NUCLE_pct']
    if list(df.columns) != required:
        raise ValueError('Unexpected columns')
    if len(df) != 25 or not df.error_code.is_unique:
        raise ValueError('Invalid category records')
    if df.isna().any().any():
        raise ValueError('Missing values')
    pct = df[['FCE_pct', 'NUCLE_pct']].apply(pd.to_numeric, errors='coerce')
    if not pct.apply(lambda s: s.between(0, 100).all()).all():
        raise ValueError('Invalid percentages')
    if not (pct.sum().sub(100).abs() <= 0.15).all():
        raise ValueError('Invalid distribution')
    if not set(FOCUS).issubset(df.error_code):
        raise ValueError('Missing focus category')
    return df.assign(FCE_pct=pct.FCE_pct, NUCLE_pct=pct.NUCLE_pct)

def compare(df):
    df = validate(df)
    focus = df[df.error_code.isin(FOCUS)].copy()
    focus['gap_pp'] = (focus.NUCLE_pct - focus.FCE_pct).round(2)
    return focus.sort_values('FCE_pct', ascending=False)

def main(data_path=DATA, output_dir=OUT):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    focus = compare(pd.read_csv(data_path))
    focus.to_csv(output_dir / 'grammar_comparison.csv', index=False)
    totals = focus[['FCE_pct', 'NUCLE_pct']].sum().round(2)
    print('ENGLISH ERROR ANALYZER')
    print('Source: Bryant et al. (2019), Table 4; 52,671 FCE + 44,482 NUCLE edits')
    print(focus.to_string(index=False))
    print('\nSelected categories (% of all edits):\n', totals.to_string())
    # Chart 1: compare percentages, with a common baseline.
    chart = focus.set_index('category')[['FCE_pct', 'NUCLE_pct']].rename(columns={'FCE_pct':'FCE','NUCLE_pct':'NUCLE'})
    ax = chart.plot.barh(figsize=(9, 4.7), color=['#187C91', '#D58A35'], width=.74)
    ax.invert_yaxis(); ax.set_xlabel('Share of all annotated edits (%)'); ax.set_ylabel('')
    ax.set_title('Six grammar categories in two learner corpora', loc='left', fontweight='bold')
    ax.set_xlim(0, 19); ax.grid(axis='x', alpha=.2); ax.set_axisbelow(True)
    for bars in ax.containers: ax.bar_label(bars, fmt='%.2f', fontsize=9, padding=3)
    ax.legend(frameon=False, loc='lower right'); ax.spines[['top','right']].set_visible(False)
    plt.tight_layout(); plt.savefig(output_dir/'grammar_comparison.png', dpi=180); plt.close()
    # Chart 2: differences in percentage points, not percentage growth.
    gap = focus.sort_values('gap_pp').set_index('category').gap_pp
    ax = gap.plot.barh(figsize=(9, 4.2), color=['#187C91' if x < 0 else '#D58A35' for x in gap])
    ax.axvline(0, color='#333333', linewidth=.8); ax.set_xlabel('NUCLE minus FCE (percentage points)'); ax.set_ylabel('')
    ax.set_title('Differences between learner corpora', loc='left', fontweight='bold')
    ax.set_xlim(-5, 6.5); ax.grid(axis='x', alpha=.2); ax.set_axisbelow(True)
    ax.bar_label(ax.containers[0], fmt='%+.2f', padding=4, fontsize=9)
    ax.spines[['top','right']].set_visible(False); plt.tight_layout(); plt.savefig(output_dir/'percentage_point_gaps.png', dpi=180); plt.close()
    print('\nSaved both charts and comparison CSV to output/.')

if __name__ == '__main__':
    main()
