"""An offline MLP classifier on the bundled Iris dataset, with held-out evaluation."""
import json
import warnings
from sklearn.datasets import load_iris
from sklearn.dummy import DummyClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def train_and_evaluate():
    data = load_iris()
    x_train, x_test, y_train, y_test = train_test_split(data.data, data.target,
        test_size=0.2, stratify=data.target, random_state=42)
    baseline = DummyClassifier(strategy='most_frequent').fit(x_train, y_train)
    model = make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(16,),
        solver='lbfgs', alpha=0.1, max_iter=1000, random_state=42))
    # Treat nonconvergence as an error rather than reporting an unchecked fit.
    with warnings.catch_warnings():
        warnings.simplefilter('error', ConvergenceWarning)
        model.fit(x_train, y_train)
    prediction = model.predict(x_test)
    probabilities = model.predict_proba(x_test)
    return {'dataset': 'sklearn.datasets.load_iris', 'train_rows': len(y_train),
        'test_rows': len(y_test), 'accuracy': accuracy_score(y_test,prediction),
        'macro_f1': f1_score(y_test,prediction,average='macro'),
        'baseline_accuracy': accuracy_score(y_test,baseline.predict(x_test)),
        'confusion_matrix': confusion_matrix(y_test,prediction,labels=[0,1,2]).tolist(),
        'probability_rows': probabilities.tolist(),
        'limitations': 'Small, curated dataset; one fixed split; no real deployment claim.'}


if __name__ == '__main__':
    print(json.dumps(train_and_evaluate(),indent=2))
