# English Error Analyzer
Big Data final project | English Learning Through Technology and Data Innovation

## Purpose
Compare six teachable grammar error categories using real aggregate data from two English learner corpora. The full input contains 25 category rows; it represents published percentages of 52,671 FCE and 44,482 NUCLE annotated edits. It does not contain 97,153 individual records, personal data, or original learner texts.

## Run a fresh copy on Ubuntu / Linux
Clone this repository and open its directory:

```bash
git clone https://github.com/jeremik02-afk/English-Error-Analyzer.git
cd English-Error-Analyzer
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --timeout 120 --retries 8 -r requirements.txt
bash run.sh
```

If `venv` is unavailable, install your distribution's Python venv support first. `requirements-tested.txt` records the package versions used with Python 3.14.4 in the verified environment. Use the broader `requirements.txt` for another supported Python version.

## Outputs and submission files
The analysis writes `output/grammar_comparison.csv`, `output/grammar_comparison.png`, and `output/percentage_point_gaps.png`. The included outputs also allow an offline demonstration.

- `English_Error_Analyzer_Report.pdf`: four-page report in English.
- `English_Error_Analyzer_Presentation.pptx`: six slides with editable charts and speaker notes.
- `Presentation_Practice.md`: individual English presentation script and questions.
- `Defense_Guide.txt`: explanation of the code and demonstration steps in English.

The report and presentation are retained as original academic deliverables.

## Data dictionary
- `error_code`: standardized ERRANT error category (unique).
- `category`: readable English category label.
- `FCE_pct`: percentage of all annotated edits in FCE belonging to that category.
- `NUCLE_pct`: same measure in NUCLE.
- `gap_pp` (output): NUCLE_pct minus FCE_pct, measured in percentage points.

Source: Bryant, C., Felice, M., Andersen, Ø. E., & Briscoe, T. (2019). The BEA-2019 Shared Task on Grammatical Error Correction. Table 4, p. 56. https://aclanthology.org/W19-4406/
The dataset transcribes the FCE and NUCLE percentages from the linguistic category section only, not the separate edit-operation section. Labels are simplified for classroom use. The six categories were chosen for their educational relevance, not as the six largest categories overall. Percentages are rounded in the publication. A share of edits is not a percentage of students, nor a rate per word. Differences are descriptive, not causal. The corpora are not a sample of current ITSE students.

AI disclosure: ChatGPT assisted with drafting, Python code and visualization preparation. Verify source and code, run the script, and be ready to explain the results before submitting.

## Architecture and quality checks

```mermaid
flowchart LR
    A[Published aggregate CSV] --> B[Validation]
    B --> C[Category comparison]
    C --> D[CSV export]
    C --> E[Matplotlib charts]
```

- `grammar_analysis.py`: reusable validation and comparison functions.
- `analyze.py`: command-line entry point and visualization.
- `tests/`: regression and invalid-input tests.
- `.github/workflows/ci.yml`: automated tests and analysis on Python 3.11 and 3.12.

To run the tests in the activated virtual environment:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python analyze.py
```

## Charts

![Grammar comparison](output/grammar_comparison.png)

![Percentage-point gaps](output/percentage_point_gaps.png)
