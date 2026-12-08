import csv
import math
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pytest
from calculator import calculate
from csv_analysis import DEFAULT_DATA, load, summarize
from file_processor import process
from neural_classifier import train_and_evaluate
from sql_analysis import analyze
from visualization import render

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize('operation,a,b,expected', [('add',2,3,5),('subtract',2,3,-1),('multiply',-2,3,-6),('divide',7,2,3.5)])
def test_calculator(operation,a,b,expected):
    assert calculate(operation,a,b) == expected


@pytest.mark.parametrize('operation,a,b', [('divide',1,0),('add',math.nan,2),('add',math.inf,2),('multiply',1e308,1e308),('unknown',1,2)])
def test_calculator_invalid(operation,a,b):
    with pytest.raises(ValueError):
        calculate(operation,a,b)


def test_file_counts_and_deterministic_ties(tmp_path):
    path = tmp_path/'words.txt'
    path.write_text('ML ml\nData café\n',encoding='utf-8')
    result = process(path)
    assert result['lines'] == 2 and result['words'] == 4
    assert result['top_words'] == [('ml',2),('café',1),('data',1)]
    path.write_text('',encoding='utf-8')
    assert process(path)['words'] == 0


def test_file_not_found_is_not_suppressed(tmp_path):
    with pytest.raises(FileNotFoundError):
        process(tmp_path/'absent.txt')


def test_csv_and_sql_observed_denominators():
    rows = load(DEFAULT_DATA)
    report = summarize(rows)
    assert report == {'A':{'rows':3,'observed':2,'missing':1,'mean_minutes':37.5},
                      'B':{'rows':3,'observed':3,'missing':0,'mean_minutes':35.0}}
    assert analyze(rows) == report
    assert sum(row['minutes'] == 0 for row in rows) == 1


@pytest.mark.parametrize('value', ['-1','nan','inf','oops'])
def test_csv_rejects_invalid_minutes(tmp_path,value):
    path = tmp_path/'bad.csv'
    text = DEFAULT_DATA.read_text(encoding='utf-8').replace(',30,',f',{value},',1)
    path.write_text(text,encoding='utf-8')
    with pytest.raises(ValueError):
        load(path)


def test_duplicate_session_fails(tmp_path):
    path = tmp_path/'duplicates.csv'
    text = DEFAULT_DATA.read_text(encoding='utf-8')
    path.write_text(text+text.splitlines()[1]+'\n',encoding='utf-8')
    with pytest.raises(ValueError,match='duplicate'):
        load(path)


def test_all_missing_is_explicit():
    rows = [{'session_id':'a','cohort':'A','minutes':None}]
    assert summarize(rows)['A']['mean_minutes'] is None
    assert analyze(rows) == summarize(rows)
    with pytest.raises(ValueError,match='no observed'):
        render(summarize(rows))


def test_svg_is_well_formed_and_labels_denominators():
    svg = render(summarize(load(DEFAULT_DATA)))
    tree = ET.fromstring(svg)
    assert tree.attrib['role'] == 'img'
    assert '37.5 min' in svg and '35.0 min' in svg
    assert 'n=2/3' in svg and 'n=3/3' in svg
    escaped = render({'<script>': {'mean_minutes':1.,'observed':1,'rows':1}})
    assert '<script>' not in escaped and '&lt;script&gt;' in escaped


def test_visualization_refuses_overwrite(tmp_path):
    output = tmp_path/'report.svg'
    output.write_text('existing',encoding='utf-8')
    result = subprocess.run([sys.executable,str(ROOT/'projects'/'code'/'visualization.py'),str(output)],capture_output=True,text=True,timeout=10)
    assert result.returncode != 0
    assert output.read_text(encoding='utf-8') == 'existing'


def test_calculator_cli_and_error():
    program = str(ROOT/'projects'/'code'/'calculator.py')
    good = subprocess.run([sys.executable,program,'divide','7','2'],capture_output=True,text=True,timeout=10)
    assert good.returncode == 0 and good.stdout.strip() == '3.5'
    bad = subprocess.run([sys.executable,program,'divide','7','0'],capture_output=True,text=True,timeout=10)
    assert bad.returncode != 0 and 'cannot divide' in bad.stderr


def test_mlp_evaluation_contract():
    report = train_and_evaluate()
    assert report['train_rows'] == 120 and report['test_rows'] == 30
    assert sum(map(sum,report['confusion_matrix'])) == 30
    for metric in ('accuracy','macro_f1','baseline_accuracy'):
        assert 0 <= report[metric] <= 1
    probabilities = np.array(report['probability_rows'])
    assert probabilities.shape == (30,3) and np.isfinite(probabilities).all()
    np.testing.assert_allclose(probabilities.sum(axis=1),1,atol=1e-12)


def test_pandas_json_sql_round_trip(tmp_path):
    import sqlite3
    import pandas as pd
    df = pd.read_csv(DEFAULT_DATA)
    path = tmp_path/'records.json'
    df.to_json(path,orient='records')
    restored = pd.read_json(path,orient='records')
    # Canonicalize the declared CSV date-string schema after JSON inference.
    restored['date'] = pd.to_datetime(restored['date']).dt.strftime('%Y-%m-%d')
    pd.testing.assert_frame_equal(restored,df,check_dtype=False)
    connection = sqlite3.connect(':memory:')
    try:
        df.to_sql('sessions',connection,index=False)
        selected = pd.read_sql_query('SELECT * FROM sessions WHERE cohort = ?',connection,params=['A'])
        assert len(selected) == 3 and selected['minutes'].mean() == 37.5
    finally:
        connection.close()
