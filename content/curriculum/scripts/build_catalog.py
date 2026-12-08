"""Build the catalog from the reviewed taxonomy; preserve authored lesson metadata."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# A semicolon separates lessons. Commas within a lesson enumerate its subtopics.
TAXONOMY = '''
development|Computer and Development Fundamentals
Computer systems|Computer fundamentals; CPU, RAM, storage and GPU; Operating system basics; File systems
Developer workflow|Terminal and command line; VS Code; Python installation; Jupyter; Google Colab; Git and GitHub; Virtual environments; Package management
python|Python Programming
Python foundations|Python introduction; Installation and environment setup; Variables; Data types and type conversion; Operators; Conditions; Loops; Strings
Collections and functions|Lists; Tuples; Sets; Dictionaries; Functions; Comprehensions; Basic problem solving
Program design|Lambda; Recursion; OOP, classes and objects; Inheritance and polymorphism; Encapsulation and abstraction; Modules and packages; Exception handling; File handling and context managers
Reliable Python|Iterables and iterators; Generators; Decorators; Type hints; Logging; Debugging; Unit testing; Advanced Python, descriptors and concurrency
data-tools|Python Libraries and Data Handling
NumPy|Array creation, dimensions and shape; Reshaping, indexing and slicing; Broadcasting and vectorization; Aggregation and matrix operations; Random operations and linear algebra; Performance comparisons
Pandas|Series, DataFrames and inspection; CSV, Excel, JSON and SQL integration; Filtering, sorting, loc and iloc; Missing values and duplicates; GroupBy, apply and transform; Merge, join and concat; Pivot tables and datetime operations; Memory optimization
Scientific ecosystem|Matplotlib; Seaborn; Plotly; SciPy; Statsmodels; SymPy; Scikit-learn; Joblib
Data acquisition|Requests and APIs; BeautifulSoup and web scraping; SQLAlchemy; CSV and JSON; Excel and Parquet; SQL
mathematics|Mathematics for ML
Algebra and notation|Basic algebra and functions; Exponents and logarithms; Summation notation
Linear algebra|Scalars, vectors, matrices and tensors; Dot products and matrix multiplication; Transpose and inverse; Determinants and rank; Vector spaces; Eigenvalues and eigenvectors; SVD
Calculus and optimization|Limits and derivatives; Partial derivatives and chain rule; Gradients, Jacobians and Hessians; Optimization
Probability|Conditional probability and Bayes theorem; Random variables and probability distributions; Expected value and variance
Statistics|Sampling and Central Limit Theorem; Hypothesis testing and p-values; Confidence intervals; Maximum Likelihood Estimation
Information theory|Entropy and cross entropy; KL divergence and mutual information
eda|Data Analysis and EDA
Data understanding|Data types and dataset understanding; Data quality; Missing data; Outliers and distribution analysis
Exploration|Univariate analysis; Bivariate analysis; Multivariate analysis; Skewness and kurtosis; Correlation and covariance; Visualization; Data leakage; EDA reports
ml-foundations|Machine Learning Fundamentals
Learning paradigms|AI vs ML vs DL; Traditional programming vs ML; Supervised learning; Unsupervised learning; Semi-supervised learning; Self-supervised learning; Reinforcement learning
Problem framing|Regression, classification and clustering; Features, labels, parameters and hyperparameters; Training, validation and testing; Generalization, overfitting and underfitting; Bias-variance trade-off and regularization; ML lifecycle and problem framing
preprocessing|Data Preprocessing and Feature Engineering
Missingness and outliers|MCAR, MAR and MNAR; Mean, median and mode imputation; KNN and iterative imputation; Z-score and IQR outlier handling
Transformations|Label, ordinal and one-hot encoding; Target encoding; Standardization, normalization and robust scaling; Log, Box-Cox and Yeo-Johnson transformations; Binning
Feature design|Feature creation, selection and extraction; Polynomial and interaction features; Scikit-learn pipelines
dimensionality|Dimensionality Reduction
Linear representations|Curse of dimensionality; Feature selection vs extraction; PCA, covariance matrix and principal components; Eigenvectors, eigenvalues and explained variance; SVD; LDA
Nonlinear representations|t-SNE; UMAP
supervised|Supervised Machine Learning
Regression|Simple Linear Regression; Multiple Linear Regression and Ordinary Least Squares; Polynomial Regression; Ridge, Lasso and ElasticNet; Gradient Descent; SGD and Mini-batch Gradient Descent
Classification|Perceptron; Logistic Regression, sigmoid and log odds; Maximum Likelihood and Binary Cross Entropy; Multiclass Classification and softmax; Decision Thresholds
Additional supervised models|K-Nearest Neighbors; Support Vector Machines and kernels; Naive Bayes
Regression metrics|MAE, MSE and RMSE; R-squared and Adjusted R-squared
Classification metrics|Confusion Matrix, accuracy and specificity; Precision, recall and F1; ROC-AUC and PR-AUC
ensembles|Trees and Ensemble Learning
Trees|Decision Trees; Entropy, Gini and Information Gain; Tree pruning
Bagging|Voting; Bootstrap sampling and bagging; Random Forest and out-of-bag evaluation
Boosting and combination|AdaBoost; Gradient Boosting; Stacking and blending; XGBoost; LightGBM; CatBoost
unsupervised|Unsupervised Learning
Clustering|Distance metrics; K-Means; Elbow method and silhouette score; Hierarchical clustering and dendrogram; DBSCAN; Gaussian Mixture Models
Anomaly detection|Isolation Forest; Local Outlier Factor; One-Class SVM
evaluation|Model Evaluation and Optimization
Validation|Train-validation-test splitting; K-Fold and Stratified K-Fold; Time-series validation; Cross-validation; Learning curves and validation curves
Search and decisions|Grid Search and Random Search; Bayesian Optimization and Optuna; Class imbalance and class weights; Undersampling, oversampling and SMOTE; Threshold tuning; Calibration; Model selection
deep-learning|Deep Learning
Neural foundations|Artificial neurons and perceptrons; Neural networks and forward propagation; Backpropagation and chain rule; Sigmoid, tanh, ReLU, Leaky ReLU, GELU and softmax; Loss functions
Training|SGD, Momentum and RMSProp; Adam and AdamW; Weight initialization; Dropout and regularization; Batch normalization and layer normalization; PyTorch; TensorFlow and Keras
Architectures|CNN; RNN; LSTM and GRU; Attention; Transformers
nlp-generative|NLP and Generative AI
Classical NLP|Text preprocessing, stemming and lemmatization; Tokenization and N-grams; Bag of Words and TF-IDF; Word2Vec, GloVe and embeddings; Text classification and sentiment analysis
Language models|Transformers and BERT; LLM fundamentals and tokenization; Attention and pretraining; Fine-tuning; Prompt engineering
Retrieval systems|Semantic search and vector databases; RAG architecture; Chunking and retrieval; Reranking; RAG evaluation; Hallucinations and guardrails; LLM deployment
specialized|Specialized ML
Computer Vision|Image processing, pixels and channels; Convolution, kernels and pooling; CNN classification; Object detection; Segmentation; Transfer learning
Time Series|Trend, seasonality and stationarity; Autocorrelation and differencing; Lag features; ARIMA and SARIMA; Forecasting and evaluation
Recommendation Systems|Content-based filtering; Collaborative filtering and user-item matrices; Similarity; Matrix factorization; Ranking metrics
Reinforcement Learning|Agent, environment, states, actions and rewards; Policies and MDP; Q-learning; Exploration and exploitation; Deep Q Networks
software-engineering|Software Engineering for ML
Engineering foundations|Data structures; Algorithms and Big O; Git and GitHub; Clean code and project architecture; Unit tests and integration tests
Service engineering|APIs and REST; FastAPI and Pydantic; Logging and configuration; Dependency management; Debugging
mlops|MLOps and Production Engineering
Artifacts and inference|ML lifecycle in production; Model serialization; Batch inference and real-time inference; Docker and containers; MLflow, experiment tracking and model registry; DVC and dataset versioning
Delivery infrastructure|CI/CD and deployment; Cloud fundamentals, AWS, Azure and Google Cloud; Workflow orchestration, Airflow and Prefect
Operations and systems|Model monitoring, data drift and concept drift; Retraining; Logging and alerting; Model rollback; Feature stores; ML system design and scalability; Security and Responsible AI
portfolio|Projects and Interviews
Practice projects|Python projects; Data analysis projects; SQL projects; Regression projects; Classification projects; Clustering projects; NLP projects; Deep Learning projects; Time Series projects; Production ML projects
Career preparation|ML system design; Interview questions; Resume projects and GitHub portfolio
'''


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def build():
    old_path = ROOT / 'manifest.json'
    old = json.loads(old_path.read_text(encoding='utf-8')) if old_path.exists() else {'tracks': []}
    authored = {l['id']: l for t in old['tracks'] for m in t['modules'] for l in m['lessons'] if l['status'] != 'planned'}
    tracks = []
    for line in TAXONOMY.strip().splitlines():
        left, right = line.split('|', 1)
        if left == left.lower() and ' ' not in left:
            tracks.append(dict(id=left, title=right, description=f'{right}: concepts, practice and engineering decisions.', order=len(tracks), modules=[]))
        else:
            t = tracks[-1]
            module = dict(id=f"{t['id']}-{slug(left)}", title=left, order=len(t['modules']) + 1, lessons=[])
            for title in right.split('; '):
                lid = f"{t['id']}-{slug(title)}"
                lesson = dict(id=lid, title=title, slug=lid, level='beginner' if t['order'] < 3 else 'intermediate' if t['order'] < 12 else 'advanced', estimatedMinutes=60, status='planned', prerequisites=[], path=f"lessons/{t['id']}/{lid}.mdx", topics=[x.strip() for x in title.split(',')])
                if lid == 'python-python-introduction':
                    lesson['topics'] = ['Python introduction','Python syntax','Source code and interpreter','Scripts and notebooks']
                elif lid == 'data-tools-sql':
                    lesson['topics'] = ['SQL','SELECT and filtering','GROUP BY and HAVING','Joins','NULL semantics','Window functions','Indexes and query plans','Parameterized queries']
                selected = authored.get(lid, lesson)
                selected['topics'] = lesson['topics']
                module['lessons'].append(selected)
            t['modules'].append(module)
    # Prerequisites mean prior instruction, not a claim that all preceding tracks are mandatory.
    anchors = {t['id']: t['modules'][-1]['lessons'][-1]['id'] for t in tracks}
    dependencies = {'python': [], 'data-tools': ['python'], 'mathematics': ['python'], 'eda': ['data-tools'], 'ml-foundations': ['eda'], 'preprocessing': ['ml-foundations'], 'dimensionality': ['mathematics','preprocessing'], 'supervised': ['mathematics','preprocessing'], 'ensembles': ['supervised'], 'unsupervised': ['preprocessing'], 'evaluation': ['supervised'], 'deep-learning': ['supervised','evaluation'], 'nlp-generative': ['deep-learning'], 'specialized': ['deep-learning'], 'software-engineering': ['python'], 'mlops': ['software-engineering','evaluation'], 'portfolio': ['mlops']}
    for t in tracks:
        previous = None
        for m in t['modules']:
            for l in m['lessons']:
                if l['id'] not in authored:
                    l['prerequisites'] = [previous] if previous else [anchors[x] for x in dependencies.get(t['id'], [])]
                previous = l['id']
        (ROOT / 'tracks').mkdir(exist_ok=True)
        (ROOT / 'tracks' / f"{t['id']}.json").write_text(json.dumps(t, indent=2) + '\n', encoding='utf-8', newline='\n')
    manifest = dict(schemaVersion='1.0.0', tracks=tracks)
    old_path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8', newline='\n')
    graph = {l['id']: l['prerequisites'] for t in tracks for m in t['modules'] for l in m['lessons']}
    (ROOT / 'prerequisites.json').write_text(json.dumps(graph, indent=2) + '\n', encoding='utf-8', newline='\n')
    lines = ['# Complete master curriculum taxonomy', '', 'The manifest is authoritative. Status is shown for each lesson; a planned entry is not a delivered lesson.', '']
    for t in tracks:
        lines.extend([f"## Track {t['order']}: {t['title']}", ''])
        for m in t['modules']:
            lines.extend([f"### {m['title']}", ''])
            lines.extend(f"- `{l['id']}` — {l['title']} ({l['status']})" for l in m['lessons'])
            lines.append('')
    (ROOT/'taxonomy.md').write_text('\n'.join(lines),encoding='utf-8', newline='\n')
    return manifest


if __name__ == '__main__':
    build()
