"""Ten complete offline portfolio capstones; no services or paid APIs.

Run from any directory: python portfolio_lab.py <name|all>.
All reports are measured on local/bundled or explicitly synthetic inputs.
"""
import argparse
import csv
import hashlib
import json
import math
import platform
import sqlite3
import tempfile
from pathlib import Path

import numpy as np

ROOT=Path(__file__).resolve().parents[2]


def python_project():
    """Stream a supplied synthetic fixture with explicit missing-value counts."""
    with (ROOT/'datasets'/'study_sessions.csv').open(encoding='utf-8',newline='') as handle:
        rows=list(csv.DictReader(handle))
    ids=[r['session_id'] for r in rows]
    if len(set(ids))!=len(ids): raise ValueError('duplicate session ID')
    observed=[float(r['minutes']) for r in rows if r['minutes']!='']
    if not all(math.isfinite(v) and v>=0 for v in observed): raise ValueError('minutes')
    return dict(dataset='synthetic study_sessions.csv',rows=len(rows),observed=len(observed),missing=len(rows)-len(observed),mean_minutes=sum(observed)/len(observed))


def data_project():
    import pandas as pd
    frame=pd.read_csv(ROOT/'datasets'/'study_sessions.csv')
    if frame.session_id.duplicated().any(): raise ValueError('duplicate session ID')
    grouped=frame.groupby('cohort',sort=True).minutes.agg(['size','count','mean'])
    return dict(dataset='synthetic study_sessions.csv',cohorts={key:dict(rows=int(r['size']),observed=int(r['count']),missing=int(r['size']-r['count']),mean_minutes=float(r['mean'])) for key,r in grouped.iterrows()})


def sql_project():
    with (ROOT/'datasets'/'study_sessions.csv').open(encoding='utf-8',newline='') as handle: rows=list(csv.DictReader(handle))
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE sessions(id TEXT PRIMARY KEY,cohort TEXT,minutes REAL CHECK(minutes>=0))')
        db.executemany('INSERT INTO sessions VALUES (?,?,?)',[(r['session_id'],r['cohort'],float(r['minutes']) if r['minutes'] else None) for r in rows])
        result=db.execute('SELECT cohort,COUNT(*),COUNT(minutes),AVG(minutes) FROM sessions GROUP BY cohort ORDER BY cohort').fetchall()
    return dict(dataset='synthetic study_sessions.csv',cohorts={key:dict(rows=n,observed=obs,missing=n-obs,mean_minutes=mean) for key,n,obs,mean in result})


def regression_project():
    from sklearn.dummy import DummyRegressor
    from sklearn.linear_model import Ridge
    from sklearn.metrics import mean_absolute_error,mean_squared_error
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    rng=np.random.default_rng(31); X=rng.normal(size=(160,3))
    y=2*X[:,0]-X[:,1]+.5*X[:,2]+rng.normal(scale=.2,size=160)
    a,b,c,d=train_test_split(X,y,test_size=.25,random_state=31)
    model=make_pipeline(StandardScaler(),Ridge(alpha=1.)).fit(a,c)
    baseline=DummyRegressor().fit(a,c); p=model.predict(b)
    return dict(dataset='generated linear signal, seed 31; not housing or clinical data',train_rows=len(c),test_rows=len(d),mae=float(mean_absolute_error(d,p)),rmse=float(np.sqrt(mean_squared_error(d,p))),baseline_mae=float(mean_absolute_error(d,baseline.predict(b))))


def classification_project():
    from sklearn.datasets import load_iris
    from sklearn.dummy import DummyClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score,confusion_matrix,f1_score
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    data=load_iris(); a,b,c,d=train_test_split(data.data,data.target,test_size=.2,stratify=data.target,random_state=31)
    model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000,random_state=31)).fit(a,c)
    p=model.predict(b); base=DummyClassifier(strategy='most_frequent').fit(a,c)
    return dict(dataset='bundled sklearn Iris; see official load_iris dataset description',train_rows=len(c),test_rows=len(d),accuracy=float(accuracy_score(d,p)),macro_f1=float(f1_score(d,p,average='macro')),baseline_accuracy=float(accuracy_score(d,base.predict(b))),confusion_matrix=confusion_matrix(d,p,labels=[0,1,2]).tolist())


def clustering_project():
    from sklearn.cluster import KMeans
    from sklearn.datasets import make_blobs
    from sklearn.metrics import adjusted_rand_score,silhouette_score
    X,truth=make_blobs(n_samples=120,centers=3,cluster_std=.7,random_state=31)
    labels=KMeans(n_clusters=3,n_init=10,random_state=31).fit_predict(X)
    return dict(dataset='synthetic Gaussian blobs, seed 31; not customer segments',rows=len(X),clusters=int(len(np.unique(labels))),silhouette=float(silhouette_score(X,labels)),synthetic_truth_ari=float(adjusted_rand_score(truth,labels)))


def nlp_project():
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import f1_score,confusion_matrix
    from sklearn.pipeline import make_pipeline
    train=['good helpful service','great useful reply','excellent helpful answer','good quick support','bad broken service','awful slow reply','terrible broken answer','bad useless support']
    y=[1,1,1,1,0,0,0,0]
    test=['good helpful reply','bad broken support','not good service','not bad service']; target=[1,0,0,1]
    model=make_pipeline(TfidfVectorizer(ngram_range=(1,2)),LogisticRegression(random_state=31)).fit(train,y)
    pred=model.predict(test)
    return dict(dataset='original synthetic English sentiment strings; tiny smoke corpus',train_rows=len(train),test_rows=len(test),macro_f1=float(f1_score(target,pred,average='macro')),confusion_matrix=confusion_matrix(target,pred,labels=[0,1]).tolist(),cases=[dict(text=t,target=int(g),prediction=int(p)) for t,g,p in zip(test,target,pred)],limitations='Negation cases deliberately expose a lexical baseline limitation; no real-world sentiment claim.')


def deep_learning_project():
    from neural_classifier import train_and_evaluate
    report=train_and_evaluate()
    report.pop('probability_rows')
    return report


def time_series_project():
    t=np.arange(48); y=20+.2*t+np.tile([2.,-1.,0.,-1.],12)
    origins=list(range(24,44)); errors=[]; seasonal=[]
    for origin in origins:
        errors.append(y[origin+1]-y[origin])
        seasonal.append(y[origin+1]-y[origin+1-4])
    return dict(dataset='synthetic additive trend + period-four pattern, exactly documented in code',origins=len(origins),horizon=1,naive_mae=float(np.abs(errors).mean()),seasonal_naive_mae=float(np.abs(seasonal).mean()),limitations='Known toy process; no independent real forecasting claim.')


def production_project():
    import joblib
    from sklearn.linear_model import LinearRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    model=make_pipeline(StandardScaler(),LinearRegression()).fit([[0.],[1.],[2.]],[1.,3.,5.])
    query=np.array([[1.5],[3.]])
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp); artifact=root/'model.joblib'; joblib.dump(model,artifact)
        digest=hashlib.sha256(artifact.read_bytes()).hexdigest()
        registry={'toy-v1':{'path':artifact.name,'sha256':digest,'schema':'one-finite-feature'}}
        (root/'registry.json').write_text(json.dumps(registry),encoding='utf-8')
        restored=joblib.load(artifact) # Only this test's own trusted artifact.
        prediction=restored.predict(query)
        np.testing.assert_allclose(prediction,model.predict(query),rtol=0,atol=1e-12)
        assert hashlib.sha256(artifact.read_bytes()).hexdigest()==registry['toy-v1']['sha256']
    return dict(dataset='three synthetic affine rows',prediction=prediction.tolist(),reload_equal=True,checksum_verified=True,registry_scope='temporary local metadata dictionary, not MLflow or a deployed registry',limitations='No HTTP service, container or cloud deployment.')


LABS={'python':python_project,'data':data_project,'sql':sql_project,'regression':regression_project,'classification':classification_project,'clustering':clustering_project,'nlp':nlp_project,'deep-learning':deep_learning_project,'time-series':time_series_project,'production':production_project}


def run_all():
    import pandas
    import sklearn
    sources=[Path(__file__),Path(__file__).with_name('neural_classifier.py'),ROOT/'datasets'/'study_sessions.csv']
    return {'python':platform.python_version(),'numpy':np.__version__,'pandas':pandas.__version__,'scikitLearn':sklearn.__version__,
            'sourceSha256':{p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
            'results':{name:fn() for name,fn in LABS.items()}}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',choices=[*LABS,'all'])
    args=parser.parse_args()
    print(json.dumps(run_all() if args.project=='all' else LABS[args.project](),indent=2,allow_nan=False))
