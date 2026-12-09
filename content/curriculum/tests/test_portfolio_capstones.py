"""Actual offline capstone execution and cross-implementation invariants."""
import json
import hashlib
import numpy as np
import pytest
from portfolio_lab import ROOT,run_all


def test_recorded_results_identify_current_executed_sources():
    record=json.loads((ROOT/'references'/'portfolio-results.json').read_text(encoding='utf-8'))
    assert len(record['results'])==10
    for path,digest in record['sourceSha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest


@pytest.fixture(scope='module')
def reports():
    return run_all()['results']


def test_data_and_sql_agree_and_preserve_missingness(reports):
    assert reports['data']['cohorts']==reports['sql']['cohorts']
    assert reports['data']['cohorts']['A']['observed']==2
    assert reports['data']['cohorts']['A']['missing']==1
    assert reports['python']['observed']+reports['python']['missing']==reports['python']['rows']


def test_models_report_actual_finite_heldout_results(reports):
    for name in ['classification','deep-learning','nlp']:
        result=reports[name]
        assert 0<=result['macro_f1']<=1
        assert np.asarray(result['confusion_matrix']).sum()==result['test_rows']
    assert reports['regression']['train_rows']==120
    assert reports['regression']['test_rows']==40
    assert np.isfinite(reports['regression']['mae'])
    assert -1<=reports['clustering']['silhouette']<=1


def test_temporal_baseline_and_reload_contracts(reports):
    assert reports['time-series']['origins']==20
    assert abs(reports['time-series']['seasonal_naive_mae']-.8)<1e-12
    assert reports['production']['reload_equal'] and reports['production']['checksum_verified']
    np.testing.assert_allclose(reports['production']['prediction'],[4.,7.])
    json.dumps(reports,allow_nan=False)
