# Sources and verification

Sources supplement original explanations; no textbook chapters or video transcripts are reproduced. Read API documentation matching the environment in which you run the examples. The Python tutorial expects some programming background, so the academy's first-fortnight lessons add smaller beginner-oriented steps.

| Area | Primary or established source | How used |
|---|---|---|
| Python | [Official tutorial](https://docs.python.org/3/tutorial/) and [built-ins](https://docs.python.org/3/library/functions.html) | Language semantics, signatures and error behavior. |
| NumPy | [Fundamentals](https://numpy.org/doc/stable/user/basics.html) and [broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) | Shapes, views, broadcasting and numerical APIs. |
| Pandas | [User guide](https://pandas.pydata.org/docs/user_guide/index.html) | Indexing, missingness, groupby, joins and IO. |
| Calculus | [OpenStax Calculus 1](https://openstax.org/details/books/calculus-volume-1) | Open textbook for derivative definitions and rules. |
| Probability/statistics | [OpenStax Introductory Statistics](https://openstax.org/details/books/introductory-statistics-2e) | Events, conditional probability and frequency interpretation. |
| Classical ML | [An Introduction to Statistical Learning](https://www.statlearning.com/) | Regression and evaluation context; own derivations and examples authored here. |
| Scientific optimization | [SciPy reference](https://docs.scipy.org/doc/scipy/reference/) | Stable sigmoid, probability distributions and minimization interfaces. |
| Evaluation and persistence | [Scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html) | Pipeline semantics, leakage, numerical fitting and trusted artifact loading. |
| Iris provenance | [Scikit-learn Iris loader](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html) and [UCI Iris](https://archive.ics.uci.edu/dataset/53/iris) | Bundled actual classification data; original origin and dataset terms. |
| Deep learning | [Deep Learning textbook](https://www.deeplearningbook.org/) and [PyTorch autograd](https://docs.pytorch.org/docs/stable/notes/autograd.html) | Chain rule, computation graphs and implementation distinctions. |
| RAG | [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401) | Original retrieval-augmented generation research; evaluation lesson distinguishes retrieval and generation. |
| Serialization | [Joblib persistence](https://joblib.readthedocs.io/en/latest/persistence.html) | Pickle trust and version compatibility limits. |

## CampusX supplementary mapping

Original playlist: [100 Days of Machine Learning](https://www.youtube.com/playlist?list=PLKnIA16_Rmvbr7zKYQuBfsVkjoLcJgxHH).

`campusx.json` maps four selected original video URLs to catalog lessons. Titles and CampusX authorship were fetched from YouTube's public oEmbed metadata on 2026-12-08. The exact verification URLs are retained. The playlist request returned no video rows; therefore membership is `null` (unverified), not asserted. This is a selected supplementary mapping, not a complete verified index of the original playlist. Future verification must preserve observed titles rather than guess them.

Recheck public metadata explicitly when network access is available:

```text
python scripts/verify_videos.py --checked-date YYYY-MM-DD
```

The offline validator checks the cached record format and lesson references; it does not claim ongoing link availability. New titles must be verified before inclusion. Private/deleted/unavailable entries should be recorded as unavailable without inventing replacement IDs. No transcripts or video files are fetched.
