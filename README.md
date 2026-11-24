# Inventory Discrepancy Finder

An evidence-based inventory investigation prototype for e-commerce fulfilment centres.

## 1. Problem Statement

In fulfilment centres, physical inventory can become difficult to locate when the recorded system location does not match the actual stock location. This can cause pick failures, operational delays and additional manual investigation.

This project helps identify the most likely location of missing inventory using operational scan, movement and cycle-count evidence.

## 2. Proposed Solution

The system combines multiple operational data sources:

- Put-away scans
- Move events
- Pick failures
- Cycle counts
- Location master data
- Inventory records

For a selected SKU, the discrepancy engine generates and ranks candidate locations based on available evidence. It also provides confidence levels to communicate uncertainty.

Low-confidence or contradictory cases are flagged for manual verification instead of automatic inventory correction.

## 3. Key Features

- Inventory discrepancy investigation
- SKU-level evidence analysis
- Evidence-based candidate location ranking
- Confidence classification
- WMS/system-location baseline comparison
- Ground-truth evaluation
- Data quality auditing
- Historical cycle-count contradiction detection
- Safety and failure-case testing
- Normal-day and urgent-demand scenarios
- Human-in-the-loop verification
- Operator audit logging

## 4. Application Pages

1. **Operations Overview** – Overall fulfilment and inventory information.
2. **Discrepancy Finder** – Identify suspicious inventory locations.
3. **SKU Investigation** – Review evidence for a selected SKU.
4. **Performance & Scenarios** – Compare baseline and prototype performance.
5. **Edge & Failure Cases** – Examine uncertain and contradictory situations.

## 5. Technology Stack

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Scikit-learn
- Pytest
- Synthetic fulfilment-centre data

## 6. Data Quality Audit

The project includes a data quality audit utility (`data_quality_audit.py`) to inspect CSV datasets.

Audit findings:

- 8 CSV datasets inspected.
- 30,574 total records across the datasets.
- Zero duplicate rows.
- Two missing values identified in `ground_truth.csv`.
- The two missing values represent intentionally empty candidate-location fields in the GT-003 and GT-005 scenarios.

These intentional empty values are preserved because they represent specific evaluation conditions.

## 7. Evaluation Results

The prototype was evaluated using six ground-truth scenarios.

| Metric | Result |
|---|---:|
| System/WMS Baseline Top-1 | 0% (0/2) |
| Prototype Top-1 | 100% (2/2) |
| Safety Cases | 4/4 (100%) |
| Ground-truth Cases | 6 |

The Top-1 comparison uses recoverable scenarios. The remaining scenarios evaluate safe handling of uncertainty, missing evidence, invalid locations and contradictory evidence.

## 8. Testing

The project uses automated tests with Pytest.

Latest verified test result:

**36 tests passed.**

The test suite covers:

- Baseline location identification
- Discrepancy engine functionality
- Candidate ranking
- Edge and failure cases
- Evaluation calculations
- Ground-truth evaluation
- Stakeholder validation
- Event stream loading
- Historical cycle-count contradiction handling

Run the complete test suite:

```bash
python3 -m pytest -v
```

Check Python syntax:

```bash
python3 -m py_compile discrepancy_engine.py
```

## 9. Safety and Responsible AI

The system is designed to avoid false certainty.

- Confidence levels communicate evidence strength.
- Historical cycle-count contradictions are retained as investigation evidence.
- Invalid or inactive locations are not treated as safe recommendations.
- Low-confidence cases require manual verification.
- Inventory records are not automatically corrected by the engine.
- Human operators remain responsible for final decisions.

Synthetic data is used during development and evaluation. Before production deployment, the system should be validated against real operational data.

## 10. How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the dataset if required:

```bash
python3 generate_data.py
```

Run the data quality audit:

```bash
python3 data_quality_audit.py
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## 11. Future Improvements

- Stakeholder validation using real operator feedback.
- Testing with real-world warehouse data.
- Broader performance evaluation.
- Improved monitoring and reporting.
- Production deployment readiness.

## 12. Project Status

The project currently includes an end-to-end inventory investigation application, evidence-based discrepancy engine, synthetic operational dataset, baseline comparison, ground-truth evaluation, safety mechanisms, data quality auditing and automated testing.

The current verified automated test suite contains 36 passing tests.

The prototype is intended for investigation support and human-reviewed inventory decisions. Further real-world validation is required before production deployment.
