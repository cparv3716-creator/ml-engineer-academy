"""Authored classical NLP and language-model foundations."""
from advanced_authoring import author, optional_example

def run():
    author('nlp-generative','text-preprocessing-stemming-and-lemmatization',
      title='Text preprocessing: preserve meaning before normalizing form',
      intro='Text preprocessing is a task-dependent representation decision. Unicode normalization, case handling and token cleanup can reduce irrelevant variation, while stemming and lemmatization reduce word-form variation in different ways. Aggressive cleanup can also destroy exactly the evidence a model needs.',
      objective='build a documented normalization function, distinguish stemming from lemmatization and test meaning-changing edge cases.',
      why='Raw strings can contain different encodings or surface forms for similar content. A stable representation helps matching and reproducibility, but there is no universal cleaning recipe appropriate for every language and task.',
      use='A support-ticket search system may need to match different case forms while preserving product IDs, punctuation in error messages and negation. A sentiment classifier can reverse its meaning if preprocessing removes the word not.',
      intuition='Cleaning a measuring instrument is useful; sanding off the markings is not. Normalize variation that the task considers irrelevant and retain distinctions that can change the target.',
      theory='Unicode NFC composes canonically equivalent sequences, while NFKC additionally collapses compatibility forms and can remove distinctions. casefold handles caseless matching more broadly than lower but is still a policy choice. Tokenization establishes boundaries before later transformations. Stemming uses heuristic affix rules and may produce nonwords; lemmatization selects a dictionary base form, often depending on part of speech and context. Removing all stop words is risky for sentiment and syntax. Pretrained models usually expect their own tokenizer and normalization; an additional custom stemmer can create a mismatch with pretraining.',
      math=r'Treat preprocessing as a deterministic map $f:\mathcal{S}\to\mathcal{R}$ from raw strings to representations. A desirable normalization property is idempotence, $f(f(s))=f(s)$, when input and output share the same string type. This is a software property, not a proof that meaning is preserved.',
      symbols=r'$\mathcal{S}$ is the space of source strings, $\mathcal{R}$ the representation space, s one string and f the chosen transformation. For token-list outputs, compare repeatable tokenization rather than applying a string-only function to an incompatible list.',
      derive='Choose the task-relevant equivalences first. Compose Unicode normalization, whitespace normalization and an explicit case rule. Test a canonically decomposed accent against its composed form. Then test counterexamples such as negation, case-sensitive identifiers and punctuation-heavy technical terms. Stemming and lemmatization should be optional stages with separate tests, not hidden inside an unexplained cleaning function.',
      numeric='The decomposed string cafe followed by a combining acute accent contains five code points, while composed café has four. NFC makes their representations match. The tokens good and not good must remain different if negation matters. A lookup example maps was to be, while a suffix stemmer cannot be assumed to infer that irregular form.',
      code='''import unicodedata
def normalize(text):
    return ' '.join(unicodedata.normalize('NFC',text).casefold().split())
a='Cafe\u0301'; b='CAFÉ'
assert normalize(a)==normalize(b)=='café'
assert normalize(normalize(a))==normalize(a)
assert normalize('not good')!=normalize('good')
lemma={'was':'be','cars':'car'}
assert lemma.get('was','was')=='be' ''',
      numpy='''import numpy as np
tokens=['not','good','good']; vocabulary=['good','not']
counts=np.array([tokens.count(term) for term in vocabulary])
np.testing.assert_array_equal(counts,[2,1])
assert counts.sum()==3''',
      framework=optional_example('NLTK PorterStemmer is an English heuristic and requires no downloaded corpus for this call. A real lemmatizer may require language resources and part-of-speech information; the core lookup is deliberately not presented as a general lemmatizer.','''from nltk.stem import PorterStemmer
stemmer=PorterStemmer()
assert stemmer.stem('running')=='run'
assert stemmer.stem('studies')=='studi' '''),
      output='The core checks verify canonical equivalence, idempotence and retained negation. The counts show that token multiplicity and the word not remain visible. None establishes that this normalization is correct for every task.',
      visual='raw text -> Unicode policy -> case / whitespace policy -> tokens -> optional linguistic normalization',
      practical='Version preprocessing with the model and keep raw text where governance allows. Evaluate an ablation before removing punctuation or stop words. Document language support and behavior for empty or malformed inputs.',
      assumptions='The demonstrated matching policy is caseless and canonical Unicode equivalence is desired. English stemming rules do not generalize automatically to other languages or code.',
      advantages='Explicit transformations improve reproducibility and make failures inspectable. Separate stages allow task-specific ablation and reversal where original data are retained.',
      limits='Many transformations are lossy. Word senses and context cannot be resolved reliably with a tiny dictionary or suffix rule.',
      mistakes='Deleting negation, treating stems as dictionary words, applying English rules to every language and cleaning pretrained-model input without checking its tokenizer can reduce quality.',
      compare='Character models may retain surface details; word-level lexical models benefit from some normalization; pretrained subword models often have an established preprocessing contract.',
      exercise='Add tests for C++, an empty string and a product ID AbC-12. Answer: write expected representations before implementation; preserve punctuation and case when they distinguish task-relevant identifiers instead of applying a global deletion rule.',
      problem='Does idempotence imply meaning preservation? Answer: no. Mapping every input to an empty string is idempotent but destroys all distinctions, so correctness requires task-based tests.',
      quiz='Must a stem always be a real dictionary word? A: yes; B: no. Answer B. Heuristic affix stripping may produce forms such as studi.',
      project='Build a preprocessing comparison on a small explicitly authored ticket corpus. Deliver raw and transformed examples, edge-case tests and retrieval differences for negation and technical identifiers. Record all external language-resource requirements.',
      interview='When would lowercasing be harmful? Answer: when case distinguishes identifiers or labels. How does lemmatization differ from stemming? Answer: selecting a linguistic base form versus heuristic surface reduction.',
      summary='Preprocessing encodes task assumptions. Preserve meaning, state language and Unicode policies, and distinguish tested normalization from linguistic understanding.',
      refs=[('Python Unicode normalization','https://docs.python.org/3/library/unicodedata.html'),('NLTK stemmers','https://www.nltk.org/api/nltk.stem.html')])

    author('nlp-generative','tokenization-and-n-grams',
      title='Tokenization and N-grams: boundaries define the model input',
      intro='Tokenization converts a string into a sequence of units and identifiers. N-grams then describe consecutive groups of units. Token boundaries affect vocabulary size, context length, model compatibility and what patterns a learner can observe.',
      objective='construct word and character N-grams, explain subword merging and preserve a fixed token-to-ID contract.',
      why='Numerical models do not consume abstract words directly. They require a reproducible conversion from text to discrete or vector representations. A vocabulary learned on training data provides stable feature coordinates.',
      use='Phrase features such as not good can help a lexical sentiment model distinguish a negated phrase from a positive word. A language model uses a trained tokenizer whose IDs must match the embedding rows in its checkpoint.',
      intuition='A tokenizer chooses the pieces in a sentence. N-grams slide a window over those pieces. Subword tokenization chooses smaller reusable pieces so unfamiliar words need not become entirely unknown.',
      theory='Whitespace splitting is transparent but handles punctuation, languages without spaces and technical tokens poorly. Word-level vocabularies can grow large and need unknown-token behavior. Character tokenization has a small alphabet but longer sequences. Subword methods such as byte-pair encoding learn merges over common symbol pairs; exact rules, normalization and byte handling depend on the tokenizer. Training a tokenizer is distinct from applying a frozen tokenizer. Special tokens, beginning/end markers and padding IDs are part of the contract. N-gram extraction must not cross unrelated document boundaries. Overlapping windows share tokens and therefore are not statistically independent observations.',
      math=r'For a sequence of T tokens and N-gram width n, the number of contiguous windows is $\max(0,T-n+1)$ when $n\geq1$. A vocabulary maps a token u to integer ID $v(u)$; embedding lookup selects row $E_{v(u)}$.',
      symbols=r'T is sequence length, n the window width, u one token, v the fixed token-to-ID map and E an embedding matrix. IDs identify rows; their numeric differences do not represent semantic distances.',
      derive='A complete window can start at positions zero through T-n. Count those starts to get T-n+1; if n exceeds T there are no valid windows. For subword merging, count adjacent symbol-pair occurrences on training text, select a pair under an explicit tie rule, replace it and repeat. The resulting merge list must be saved for deterministic application.',
      numeric='The tokens [not,very,good] contain three unigrams, two bigrams and one trigram. The bigrams are [not,very] and [very,good]. Starting with characters in low, merging l+o gives [lo,w]; a further merge lo+w gives [low]. This tiny example illustrates merging without claiming a trained production tokenizer.',
      code='''def ngrams(tokens,n):
    if type(n) is not int or n<1: raise ValueError('positive integer required')
    return [tuple(tokens[i:i+n]) for i in range(max(0,len(tokens)-n+1))]
assert ngrams(['not','very','good'],2)==[('not','very'),('very','good')]
assert ngrams(['one'],2)==[]
assert ngrams([],1)==[]''',
      numpy='''import numpy as np
vocab={'not':0,'very':1,'good':2}; E=np.array([[1.,0.],[0.,1.],[1.,1.]])
ids=np.array([vocab[t] for t in ['not','good']])
np.testing.assert_array_equal(E[ids],[[1.,0.],[1.,1.]])
assert len(['not','very','good'])-2+1==2''',
      framework='CountVectorizer can expose exact word N-gram features. Its analyzer and token pattern are part of the feature definition.\n\n```python\nfrom sklearn.feature_extraction.text import CountVectorizer\nv=CountVectorizer(ngram_range=(2,2))\nx=v.fit_transform(["not very good"])\nassert v.get_feature_names_out().tolist()==["not very","very good"]\nassert x.toarray().tolist()==[[1,1]]\n```',
      output='The checks establish window counts, deterministic IDs and learned phrase-feature names. Embedding rows are manually assigned for the demonstration and carry no learned semantics.',
      visual='text -> boundary rules -> tokens -> fixed vocabulary IDs -> embeddings / N-gram features',
      practical='Save tokenizer files and special-token configuration with model artifacts. Measure actual token lengths for the chosen language and text type rather than assuming a fixed words-to-tokens ratio.',
      assumptions='The simple N-gram code receives an already-tokenized document and positive integer width. Word boundaries and unknown handling are chosen separately.',
      advantages='N-grams capture local order cheaply; subwords reduce whole-word unknowns and share representations across related forms.',
      limits='N-gram vocabularies can grow rapidly and miss long-range meaning. Subword pieces are not necessarily meaningful linguistic units.',
      mistakes='Refitting vocabulary at inference, confusing token IDs with ordinal meaning, merging across document boundaries and truncating before accounting for special tokens can silently corrupt inputs.',
      compare='Word N-grams are interpretable local phrases. Character N-grams tolerate some spelling variation. Learned subwords align vocabulary size with sequence-length tradeoffs.',
      exercise='Extract character trigrams from abcd. Answer: abc and bcd. Keep spaces explicitly if the chosen representation treats them as characters.',
      problem='How many bigrams are in ten tokens? Answer: nine within one document. Two five-token documents yield eight total because no window crosses their boundary.',
      quiz='Is token ID 20 semantically twice token ID 10? A: yes; B: no. Answer B. IDs are lookup addresses, not numerical semantic measurements.',
      project='Compare word unigrams, word bigrams and character trigrams on a local authored spelling-variation corpus. Deliver feature counts, unknown behavior and train-only vocabulary tests. Preserve document boundaries and label synthetic data clearly.',
      interview='Why pair a tokenizer with its checkpoint? Answer: embedding rows were learned for specific IDs. Why can two tokenizers produce different context use? Answer: their segmentation and special-token rules differ.',
      summary='Token boundaries and ID mappings are model contracts. N-gram counts follow valid within-document windows, while subword vocabularies trade sequence length against vocabulary size.',
      refs=[('Hugging Face tokenizer summary','https://huggingface.co/docs/transformers/tokenizer_summary'),('Scikit-learn text features','https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction')])

    author('nlp-generative','bag-of-words-and-tf-idf',
      title='Bag of Words and TF-IDF: transparent sparse text features',
      intro='Bag of Words represents a document by token counts. TF-IDF reweights counts so broadly shared terms contribute differently from rare terms. These sparse representations remain strong baselines for classification and lexical retrieval.',
      objective='calculate smoothed IDF and normalized TF-IDF, fit a training-only vocabulary and interpret sparse cosine similarity.',
      why='Text models need fixed numerical features. Counts are easy to inspect, while inverse document frequency can reduce the influence of terms appearing in nearly every document.',
      use='A searchable technical knowledge base often benefits from exact identifiers and unusual terms. A lexical baseline establishes whether semantic embedding complexity is necessary and provides interpretable failure cases.',
      intuition='Counts record what appears. IDF asks how widely a term is distributed across the collection. A rare term can be more discriminative, but rarity alone does not imply relevance or truth.',
      theory='A vocabulary fixes columns and a document-term matrix stores sparse counts. Term frequency may be raw, binary or logarithmically scaled; specify the convention. This lesson follows scikit-learn smoothed IDF and raw counts before L2 normalization. Document frequency counts documents containing a term, not total occurrences. Fit vocabulary and IDF on training data only. An unseen token contributes no column under a fixed vocabulary. Empty or all-unknown documents can yield zero vectors, which need explicit handling in cosine-based applications. Bag representations discard word order unless N-grams are included.',
      math=r'$\operatorname{idf}(t)=\log((1+N)/(1+df_t))+1$, $a_{dt}=c_{dt}\operatorname{idf}(t)$, and $u_d=a_d/\|a_d\|_2$ for a nonzero document vector. Cosine similarity between normalized vectors is $u_d^Tu_q$.',
      symbols=r'N is fitted document count, df_t the number of fitted documents containing term t, c_dt its count in document d, a the unnormalized weighted vector and u its unit-length version. The Euclidean norm is the square root of the sum of squared coordinates; q denotes a query.',
      derive='Start with raw counts. Compare the smoothed corpus size to the smoothed document frequency, take a natural logarithm and add one. Multiply each column by its IDF. Divide a nonzero row by its Euclidean length. The resulting dot product depends on direction rather than document-vector magnitude.',
      numeric='For documents cat cat dog and dog, N=2, df(cat)=1 and df(dog)=2. IDFs are log(3/2)+1, about 1.4055, and 1. The first unnormalized row is [2.8109,1], then divide by its length about 2.9834. Dog has IDF one rather than zero under this convention.',
      code='''import math
docs=[['cat','cat','dog'],['dog']]; vocab=['cat','dog']; N=len(docs)
idf=[math.log((1+N)/(1+sum(t in d for d in docs)))+1 for t in vocab]
row=[docs[0].count(t)*w for t,w in zip(vocab,idf)]
norm=math.sqrt(sum(v*v for v in row)); unit=[v/norm for v in row]
assert abs(idf[0]-1.4054651081081644)<1e-12 and idf[1]==1.
assert abs(sum(v*v for v in unit)-1)<1e-12''',
      numpy='''import numpy as np
C=np.array([[2.,1.],[0.,1.]])
idf=np.log((1+len(C))/(1+(C>0).sum(axis=0)))+1
A=C*idf; U=A/np.linalg.norm(A,axis=1,keepdims=True)
np.testing.assert_allclose(idf,[np.log(1.5)+1,1])
assert 0<U[0]@U[1]<1''',
      framework='The library check verifies the exact IDF convention and feature ordering rather than assuming all TF-IDF implementations agree.\n\n```python\nimport numpy as np\nfrom sklearn.feature_extraction.text import TfidfVectorizer\nv=TfidfVectorizer(); X=v.fit_transform(["cat cat dog","dog"])\nassert v.get_feature_names_out().tolist()==["cat","dog"]\nnp.testing.assert_allclose(v.idf_,[np.log(1.5)+1,1.])\nassert v.transform(["unknown"]).nnz==0\n```',
      output='The scratch and library IDF values agree. A zero vector for an unknown-only query is a known representation limit, not a failed fit or evidence that the query has no meaning.',
      visual='training documents -> vocabulary + document frequencies -> IDF\nnew document -> fixed counts -> IDF weights -> normalized sparse vector',
      practical='Use sparse operations for large vocabularies and save the vectorizer with the model. Evaluate lexical retrieval with query relevance judgments and include identifier-heavy examples.',
      assumptions='Training documents represent the intended corpus. Tokenization and case policy are fixed. The stated smoothed formula is a convention, not the only valid IDF definition.',
      advantages='Sparse features are efficient, interpretable and strong for exact term matching. No pretrained model or external API is needed.',
      limits='Synonyms without shared terms can be missed, order is mostly lost and rare noise can receive high weight. Corpus drift changes the useful frequency distribution.',
      mistakes='Fitting on the test set, using total token count as document frequency, densifying huge sparse matrices and assuming every query has a nonzero vector produce misleading results.',
      compare='Raw counts preserve frequency magnitude; TF-IDF adds corpus reweighting. BM25 uses different document-length and saturation treatment. Dense embeddings capture different semantic relationships but require separate evaluation.',
      exercise='Add a third document containing cat only and recompute IDF. Answer: both cat and dog occur in two of three documents, so both receive log(4/3)+1 under the stated smoothing.',
      problem='Why does a term in every document receive IDF one? Answer: the smoothed ratio is one, its logarithm is zero and the final added one remains.',
      quiz='Does document frequency count repeated occurrences within one document multiple times? A: yes; B: no. Answer B. It counts documents with at least one occurrence.',
      project='Build an offline lexical search over ten authored technical notes. Deliver train/corpus boundaries, vectorizer persistence, top-k results and an evaluation table including unknown-only queries, synonyms and exact error codes.',
      interview='Why normalize rows? Answer: to compare direction rather than raw vector length under cosine similarity. Why keep sparse matrices? Answer: most vocabulary terms are absent from any one document.',
      summary='State TF and IDF conventions, fit them on the correct corpus and preserve sparse fixed-coordinate representations. Unknown terms and lost order remain visible limitations.',
      refs=[('Scikit-learn TF-IDF','https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting'),('TfidfVectorizer API','https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html')])

    author('nlp-generative','word2vec-glove-and-embeddings',
      title='Word2Vec, GloVe and embeddings: learn geometry from context',
      intro='An embedding maps a discrete item to a learned dense vector. Word2Vec learns through local prediction objectives; GloVe fits weighted relationships in corpus co-occurrence counts. Neither method assigns meaning because of a token\'s integer ID.',
      objective='calculate a negative-sampling objective, explain co-occurrence factorization and distinguish static from contextual embeddings.',
      why='One-hot vectors treat every pair of distinct words as equally unrelated. Learned dense representations can share statistical evidence among words appearing in similar contexts and reduce feature dimensionality.',
      use='A domain vocabulary may contain related terms that rarely appear in labeled examples. Unsupervised context training can supply reusable representations, although deployment still requires vocabulary, language and domain checks.',
      intuition='Words receive coordinates that help predict their neighbors. Similar predictive roles can produce related directions. The coordinates themselves are arbitrary up to transformations that preserve the objective; geometry needs evaluation rather than semantic storytelling.',
      theory='Skip-gram predicts context from a center word; CBOW predicts a center from context. Negative sampling replaces a costly full-vocabulary normalization with binary discrimination against sampled noise pairs. Input and output embedding tables play different roles. GloVe uses global co-occurrence counts and a weighting function to reduce domination by frequent pairs. Static word vectors give one vector per vocabulary item, so bank has the same vector in river-bank and financial-bank contexts. Contextual Transformer vectors depend on surrounding tokens. Unknown words and morphology need explicit handling; subword extensions are separate model choices.',
      math=r'For center v, positive context u and negative samples $u_k$, a skip-gram loss is $L=-\log\sigma(u^Tv)-\sum_k\log\sigma(-u_k^Tv)$. GloVe fits weighted squared residuals $\sum_{ij}f(C_{ij})(w_i^T\tilde w_j+b_i+\tilde b_j-\log C_{ij})^2$ over positive co-occurrences.',
      symbols=r'v and u are center and context vectors, k indexes sampled negatives and sigma is sigmoid. C_ij counts context co-occurrence, f is a nonnegative weight, w and tilde w are separate word/context vectors and b are biases. GloVe omits zero-count log terms or handles them through its specified construction.',
      derive='For one pair, binary log loss rewards a positive center-context dot product. A negative sampled pair reverses the desired sign. Differentiating positive softplus loss gives (sigmoid(score)-1) times the other vector; a negative pair contributes sigmoid(score) times its other vector. GloVe instead matches dot products plus biases to log co-occurrence, with residuals weighted by corpus count.',
      numeric='At zero positive and negative scores, each binary loss is log(2); one positive plus two negatives gives 3*log(2), about 2.0794. For vectors [1,0] and [1,1], cosine similarity is 1/sqrt(2), about 0.7071, after dividing by their lengths.',
      code='''import math
loss=3*math.log(2.)
assert abs(loss-2.0794415416798357)<1e-12
v=[1.,0.]; u=[1.,1.]
dot=sum(a*b for a,b in zip(v,u))
cos=dot/(math.sqrt(sum(a*a for a in v))*math.sqrt(sum(a*a for a in u)))
assert abs(cos-1/math.sqrt(2))<1e-12''',
      numpy='''import numpy as np
v=np.array([1.,0.]); pos=np.array([0.,1.]); neg=np.array([[1.,0.],[-1.,0.]])
positive_loss=np.logaddexp(0,-pos@v)
negative_loss=np.logaddexp(0,neg@v).sum()
assert positive_loss>0 and negative_loss>0
C=np.array([[2.,1.],[1.,3.]])
U,S,Vt=np.linalg.svd(np.log(C),full_matrices=False)
np.testing.assert_allclose((U*S)@Vt,np.log(C),atol=1e-12)''',
      framework=optional_example('Gensim Word2Vec trains a small static embedding model. The tiny corpus is only an API demonstration; its learned neighbors are not useful semantic evidence.','''from gensim.models import Word2Vec
sentences=[['cat','likes','milk'],['dog','likes','food'],['cat','eats','food']]
model=Word2Vec(sentences,vector_size=8,window=2,min_count=1,workers=1,seed=4,epochs=20)
assert model.wv['cat'].shape==(8,)
assert 'likes' in model.wv'''),
      output='The SVD check reconstructs a log-count matrix as a linear-algebra illustration; it is not a full implementation of GloVe weighting and optimization. Negative-sampling loss verifies objective arithmetic on chosen vectors, not learned semantics.',
      visual='context windows / counts -> prediction or factorization objective -> vector tables -> evaluated geometry',
      practical='Record corpus provenance and tokenizer. Evaluate downstream utility and harmful associations. Normalize explicitly for cosine search and reject zero vectors before division.',
      assumptions='Distributional context is useful for the intended task. Negative sampling follows a documented distribution. The corpus is sufficient for any semantic claims made after training.',
      advantages='Dense static vectors are compact and reusable. Context training can exploit unlabeled text without a labeled downstream task.',
      limits='Vectors can reproduce corpus biases and merge distinct senses. Small corpora and rare words produce unstable geometry; nearest neighbors are not factual assertions.',
      mistakes='Calling an SVD demo GloVe, treating ID distance as similarity, assuming cosine scores are probabilities and claiming useful semantics from a three-sentence training corpus overstate the model.',
      compare='TF-IDF represents documents through sparse terms; static word embeddings represent vocabulary items densely; contextual embeddings change with surrounding text.',
      exercise='Compute cosine similarity for [1,0] and [-1,0]. Answer: -1. A negative cosine is valid and does not represent a negative probability.',
      problem='What happens to cosine similarity when both nonzero vectors are multiplied by positive constants? Answer: the factors cancel between dot product and norms, leaving cosine unchanged.',
      quiz='Does ordinary Word2Vec produce different bank vectors for two contexts at inference? A: yes; B: no. Answer B. Its vocabulary table is static; contextual models are a different representation.',
      project='Train optional static vectors on an openly licensed domain corpus after documenting its source. Deliver vocabulary coverage, frequency-stratified neighbor checks, a downstream baseline and a bias/ambiguity analysis. Record any download separately from the offline core lab.',
      interview='Why use two embedding tables? Answer: center and context roles enter different sides of the prediction objective. Why negative sampling? Answer: it approximates a more manageable discrimination objective without full-vocabulary normalization per pair.',
      summary='Embeddings learn predictive geometry from data. Word2Vec and GloVe use different objectives, and static vectors must not be confused with contextual representations.',
      refs=[('Word2Vec negative sampling','https://arxiv.org/abs/1310.4546'),('GloVe paper','https://aclanthology.org/D14-1162/'),('Gensim Word2Vec','https://radimrehurek.com/gensim/models/word2vec.html')])

    author('nlp-generative','text-classification-and-sentiment-analysis',
      title='Text classification and sentiment: an honest lexical baseline',
      intro='Text classification assigns labels to documents or spans. Sentiment is one application, but its labels depend on target, context and annotation policy. A transparent TF-IDF pipeline makes a strong first engineering baseline before neural fine-tuning.',
      objective='fit a leakage-safe text pipeline, calculate macro F1 and inspect negation, source and label-policy failures.',
      why='A useful classifier needs more than a representation: a target definition, split strategy, decision rule and evaluation protocol. A simple end-to-end baseline reveals data problems before expensive modeling.',
      use='A product team may route negative feedback for review. Sentiment about one feature can coexist with praise for another; a binary whole-document label may not reflect the actual routing need.',
      intuition='Learn a weighted combination of visible words and phrases, then inspect where that shortcut succeeds or fails. The baseline is a measuring instrument for the task, not a declaration that language is merely a bag of words.',
      theory='Split documents before fitting vectorization and feature selection. Group related authors, duplicates or threads to avoid optimistic leakage. Use a pipeline so cross-validation refits text transformations inside each training fold. Macro F1 averages class-level F1 equally, while micro aggregates decisions and weighted averages emphasize frequent classes. In imbalanced routing, examine precision-recall tradeoffs and validation-based thresholds. Negation, sarcasm, domain shift and target ambiguity require explicit error slices. Synthetic tests are useful invariants but cannot estimate production performance.',
      math=r'For a binary class, $P=TP/(TP+FP)$, $R=TP/(TP+FN)$ and $F_1=2TP/(2TP+FP+FN)$ when the denominator is nonzero. Macro F1 is $C^{-1}\sum_{c=1}^{C}F_{1,c}$.',
      symbols=r'TP,FP,FN are true-positive, false-positive and false-negative counts for the selected class. P is precision, R recall, C the number of classes and c a class index. Define zero-division behavior explicitly when a class is never predicted or observed.',
      derive='Precision measures correctness among positive predictions, while recall measures coverage among actual positives. Their harmonic mean simplifies to the count formula after substitution. Compute this separately for each class before averaging for macro F1; averaging precision and recall first is a different calculation.',
      numeric='With TP=3, FP=1 and FN=2, precision=0.75, recall=0.6 and F1=6/9, about 0.6667. A majority-class model can have high accuracy while the minority-class recall is zero, motivating per-class reporting.',
      code='''tp,fp,fn=3,1,2
precision=tp/(tp+fp); recall=tp/(tp+fn); f1=2*tp/(2*tp+fp+fn)
assert precision==.75 and recall==.6
assert abs(f1-2/3)<1e-12''',
      numpy='''import numpy as np
y=np.array([1,1,1,1,1,0]); pred=np.array([1,1,1,0,0,1])
tp=((y==1)&(pred==1)).sum(); fp=((y==0)&(pred==1)).sum(); fn=((y==1)&(pred==0)).sum()
assert (tp,fp,fn)==(3,1,2)''',
      framework='The local corpus below is explicitly synthetic. The test checks a complete fit/predict interface and unseen vocabulary handling, without asserting a generalization score.\n\n```python\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.feature_extraction.text import TfidfVectorizer\nfrom sklearn.linear_model import LogisticRegression\ntrain=["good useful","great helpful","bad broken","awful failure"]\ny=[1,1,0,0]\nmodel=make_pipeline(TfidfVectorizer(ngram_range=(1,2)),LogisticRegression(random_state=3))\nmodel.fit(train,y)\npred=model.predict(["good helpful","bad failure","unseenword"])\nassert pred.shape==(3,) and set(pred)<={0,1}\nassert "unseenword" not in model[0].vocabulary_\n```',
      output='The count-based F1 is exact. The pipeline produces valid labels, but its four synthetic training rows do not support claims about sentiment quality or confidence calibration.',
      visual='split raw documents -> fit vectorizer + classifier on train -> validation choices -> frozen test report',
      practical='Write a label guide, retain document/source IDs and review disagreements. Report class counts, confusion matrix, macro F1 and practical error costs. Save vectorizer and classifier together.',
      assumptions='The document-level label is well-defined and available without using future information. Training and evaluation examples are separated at the actual dependence boundary.',
      advantages='Lexical pipelines are fast, inspectable and CPU-friendly. Coefficients and feature names support targeted error analysis.',
      limits='Surface patterns may fail on sarcasm, long context or new domains. Probabilities require calibration checks; ambiguous annotation can dominate measured error.',
      mistakes='Deduplicating only after splitting, fitting TF-IDF before cross-validation, using accuracy alone and reporting training predictions as test results can inflate apparent performance.',
      compare='Naive Bayes is an efficient count baseline; linear logistic models use discriminative weights; neural encoders can exploit contextual representations at higher compute and operational cost.',
      exercise='Create two negation examples with opposite labels and inspect unigram versus bigram features. Answer: a not good bigram can preserve local negation, but two examples cannot establish robust language understanding.',
      problem='For TP=0, FP=0 and FN=5, what is recall? Answer: zero. Precision has a zero denominator, so report the chosen policy rather than silently claiming perfect precision.',
      quiz='Should a vectorizer be refitted inside each cross-validation training fold? A: yes; B: no. Answer A. Vocabulary and IDF are learned transformations and must not use the validation fold.',
      project='Build a reproducible text-routing baseline on a documented licensed dataset. Deliver a data card, group-aware split, pipeline artifact, measured evaluation, error slices and a README. Keep the tiny synthetic corpus only as a smoke test.',
      interview='Why macro F1? Answer: it exposes performance across classes with equal class weight. Why preserve source IDs? Answer: they support group splits and diagnose source shortcuts.',
      summary='Define labels, split raw text correctly and fit transformations only on training data. Use simple baselines and error slices before increasing model complexity.',
      refs=[('Scikit-learn text tutorial','https://scikit-learn.org/stable/tutorial/text_analytics/working_with_text_data.html'),('Scikit-learn F1','https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html')])

    author('nlp-generative','transformers-and-bert',
      title='BERT and Transformer encoders: contextual token representations',
      intro='BERT is an encoder-style pretrained Transformer family using bidirectional context in its masked-token objective. It produces contextual token representations that can support classification, token labeling and other supervised heads. It is not simply a left-to-right text generator.',
      objective='distinguish masked and causal objectives, construct valid attention masks and select an encoder task head.',
      why='Static word vectors cannot change a token representation according to its sentence context. Bidirectional encoder pretraining lets a token representation incorporate surrounding evidence before a downstream head predicts a label.',
      use='A document classifier may use an encoder summary to identify topic. A token labeler needs predictions aligned to token positions, including rules for subword pieces and ignored padding.',
      intuition='Hide a few words and ask a reader to recover them using both sides of the sentence. Learning this task shapes representations, but the pretrained reader still needs a task-specific output rule and suitable evaluation.',
      theory='Original BERT combines masked language modeling with next-sentence prediction; later encoder variants change the recipe. Only selected masked-token targets contribute to the masked objective. Attention masks prevent padding from participating, while bidirectional context remains available among valid tokens. Special classification tokens and pooler outputs have architecture-specific meanings and are not guaranteed universal sentence embeddings. Fine-tuning updates some or all parameters for a downstream task. Token classification requires mapping word-level labels onto subword positions consistently. A randomly initialized BERT configuration tests architecture interfaces but contains no pretrained language knowledge.',
      math=r'The masked objective is $L=-|M|^{-1}\sum_{t\in M}\log p(x_t\mid\tilde x)$, where only positions in M are scored. A classification head can use $z=Wh_{cls}+b$ and categorical cross entropy against a document label.',
      symbols=r'M is the set of selected prediction positions, x_t the original token ID and tilde x the corrupted input sequence. h_cls is a chosen summary-token representation, W,b head parameters and z class logits. Empty M requires explicit handling rather than division by zero.',
      derive='Choose prediction positions, replace or perturb their visible input according to the pretraining policy, and retain original targets separately. Run bidirectional attention over valid positions. Gather logits only at the selected target positions and average their negative log probabilities. For classification, instead attach a document-level head and optimize that supervised objective.',
      numeric='Suppose two selected target probabilities are 0.5 and 0.25. Their mean negative log likelihood is (log(2)+log(4))/2, about 1.0397. Unselected tokens may inform attention but do not directly add masked-token loss terms.',
      code='''import math
p=[.5,.25]; loss=-sum(math.log(v) for v in p)/len(p)
assert abs(loss-1.0397207708399179)<1e-12
mask=[1,1,1,0,0]
assert sum(mask)==3''',
      numpy='''import numpy as np
token_losses=np.array([100.,np.log(2),200.,np.log(4)])
selected=np.array([False,True,False,True])
loss=token_losses[selected].mean()
np.testing.assert_allclose(loss,(np.log(2)+np.log(4))/2)
assert token_losses[selected].shape==(2,)''',
      framework=optional_example('Transformers can instantiate a tiny random BERT without downloading a checkpoint. The local configuration tests shapes only; useful pretrained inference would require an external model and matching tokenizer.','''import torch
from transformers import BertConfig, BertModel
cfg=BertConfig(vocab_size=20,hidden_size=16,num_hidden_layers=1,num_attention_heads=2,intermediate_size=32)
model=BertModel(cfg).eval()
ids=torch.tensor([[2,5,7,3,0]]); mask=torch.tensor([[1,1,1,1,0]])
with torch.no_grad(): out=model(input_ids=ids,attention_mask=mask)
assert out.last_hidden_state.shape==(1,5,16)'''),
      output='The masked average excludes deliberately large unselected losses. The optional architecture returns one vector per token; its random vectors are not meaningful semantic embeddings.',
      visual='token IDs + positions + padding mask -> bidirectional encoder -> contextual states -> task head',
      practical='Use the tokenizer paired with the checkpoint, track sequence truncation and align labels to retained tokens. Compare fine-tuning with a lexical baseline under the same split.',
      assumptions='Bidirectional context is allowed for the task. Token IDs and special-token conventions match model configuration. Supervised labels are independent of evaluation data.',
      advantages='Contextual representations distinguish word uses and can transfer pretraining information to labeled tasks with relatively small heads.',
      limits='Context windows are finite; pretraining can contain biases or domain gaps. Encoder scores and pooled vectors are not automatically calibrated or optimized for semantic retrieval.',
      mistakes='Applying a causal mask to a bidirectional recipe unintentionally, averaging loss over padding, misaligning subword labels and calling random BERT vectors pretrained semantics are common failures.',
      compare='Decoder-only models train causal continuation; encoder-decoder models condition target generation on a source; BERT-style encoders primarily supply contextual source representations.',
      exercise='Remove an unselected position from the loss vector without changing the two selected probabilities. Answer: the masked average remains unchanged; attention context may still change in a full model if the input token is removed.',
      problem='If only one selected token has probability 0.25, what is its loss? Answer: -log(0.25)=log(4), about 1.3863. Divide by one selected token, not total sequence length.',
      quiz='Does ordinary BERT masked pretraining forbid all right-hand context? A: yes; B: no. Answer B. Valid surrounding tokens on both sides can inform a masked-token prediction.',
      project='Create an optional tiny encoder classification experiment with documented tokenizer and licensed data. Deliver label alignment tests, truncation statistics, a lexical baseline, validation curves and a measured test report. Clearly label model downloads and training compute.',
      interview='Why ignore unselected tokens in masked loss? Answer: the selected reconstruction targets define the objective. Is every CLS vector a good sentence embedding? Answer: not without task-specific evidence.',
      summary='BERT-style encoders build contextual states with bidirectional information and a masked objective. Head selection, masking and token alignment define downstream correctness.',
      refs=[('BERT paper','https://aclanthology.org/N19-1423/'),('Transformers masked language modeling','https://huggingface.co/docs/transformers/tasks/masked_language_modeling')])

    author('nlp-generative','llm-fundamentals-and-tokenization',
      title='LLM fundamentals: token probabilities, context and decoding',
      intro='A causal language model predicts a distribution over the next token given preceding tokens. Repeated prediction and decoding produce text. Large models use rich learned representations, but probability factorization, tokenization and context limits can be understood with a tiny transparent model.',
      objective='factor a sequence probability, calculate token-level perplexity and explain how tokenizer and decoding choices affect outputs.',
      why='Predicting sequences directly would require a distribution over an enormous set of possible strings. The chain rule decomposes that task into conditional next-token predictions that can be trained and evaluated position by position.',
      use='A drafting assistant generates one token at a time while conditioning on supplied instructions and context. A fluent continuation may still be unsupported because the objective rewards plausible tokens rather than verified truth.',
      intuition='At every step the model offers a menu of next-token probabilities. A decoding rule chooses from the menu, appends the selection and asks again with the updated context. The tokenizer defines the menu items.',
      theory='Tokens may be words, characters or subwords; token counts are not fixed word counts. A checkpoint expects a particular vocabulary and special-token convention. Causal masking prevents future tokens from influencing the current prediction. Greedy decoding chooses the highest-probability next token; sampling introduces randomness, optionally modified by temperature or candidate filtering. Context length includes prompt, retrieved material and generated tokens under the model\'s rules. Pretraining, instruction tuning and preference optimization change model behavior through different objectives. Model likelihood is not an estimate that a factual claim is correct.',
      math=r'$P(x_{1:T})=\prod_{t=1}^{T}P(x_t\mid x_{<t})$. Mean token loss is $L=-T^{-1}\sum_t\log p_t$, and perplexity is $\exp(L)$. Temperature changes logits to $z_j/\tau$ before softmax for $\tau>0$.',
      symbols=r'x is a token sequence, T the number of scored tokens, p_t the assigned probability of the observed token, L mean negative log likelihood, z logits and tau positive temperature. The prefix notation means only earlier tokens. Logarithms are natural; perplexity comparisons require compatible tokenization and scoring rules.',
      derive='Apply the probability chain rule one token at a time, then take logarithms to turn the product into a sum. Negate and average to get the training objective. Exponentiating restores a geometric-scale measure of average inverse probability. Dividing logits by a smaller positive temperature increases relative differences without changing score ordering.',
      numeric='If two observed next-token probabilities are 0.5 and 0.25, joint probability is 0.125, mean loss about 1.0397 and perplexity sqrt(8), about 2.8284. These probabilities may come from a tiny toy model; the arithmetic is the same without implying useful LLM capability.',
      code='''import math
p=[.5,.25]; joint=math.prod(p); loss=-sum(map(math.log,p))/len(p)
assert joint==.125
assert abs(math.exp(loss)-math.sqrt(8))<1e-12
context_limit=16; prompt_tokens=10; reserve=4
assert prompt_tokens+reserve<=context_limit''',
      numpy='''import numpy as np
z=np.array([0.,1.,2.])
def distribution(tau):
    a=z/tau; e=np.exp(a-a.max()); return e/e.sum()
p=distribution(1.); sharp=distribution(.5)
assert sharp[-1]>p[-1] and np.argmax(sharp)==np.argmax(p)
np.testing.assert_allclose(sharp.sum(),1.)''',
      framework='SciPy supplies stable normalization for a transparent decoding distribution. A real pretrained generation pipeline additionally needs model weights, tokenizer files, a chat template if applicable and an explicit compute budget; those downloads are not part of this offline arithmetic lab.\n\n```python\nfrom scipy.special import softmax\nimport numpy as np\np=softmax([0.,1.,2.])\nassert int(np.argmax(p))==2\nassert np.isfinite(p).all() and abs(p.sum()-1)<1e-12\n```',
      output='The calculation verifies factorization, perplexity and temperature effects. Sharper distributions do not guarantee more accurate facts. The token-budget check uses already-counted toy tokens, not an invented universal tokenizer ratio.',
      visual='text -> checkpoint tokenizer -> context tokens -> next-token logits -> decoding -> append -> repeat',
      practical='Record model revision, tokenizer, prompt, generation settings and maximum new tokens. Evaluate complete tasks and unsupported claims separately from likelihood. Enforce context limits using the actual tokenizer.',
      assumptions='Probabilities refer to the same fixed tokenization and scoring positions. Temperature is positive. The product is illustrative; real sequence probabilities should be accumulated in log space.',
      advantages='Autoregressive factorization supports variable-length generation and a uniform self-supervised objective over text sequences.',
      limits='Finite context, training-data limitations and exposure to model-generated prefixes affect generation. Perplexity is not a complete task-quality or factuality metric.',
      mistakes='Comparing perplexity across incompatible tokenizers, equating likelihood with truth, assuming temperature zero is ordinary division and forgetting output-token budget produce misleading conclusions.',
      compare='Masked encoders reconstruct selected positions with bidirectional context. Retrieval systems return source material. Causal generators predict continuation and may combine with retrieval through an explicit architecture.',
      exercise='Set both observed token probabilities to 0.5. Answer: mean loss is log(2) and perplexity is two, regardless of scoring two or ten identical-probability positions.',
      problem='Why use log probabilities for long sequences? Answer: multiplying many small probabilities can underflow; summing their logarithms preserves a numerically useful scale.',
      quiz='Does a high next-token probability prove a generated claim is true? A: yes; B: no. Answer B. It measures model preference for a continuation, not external factual verification.',
      project='Build a local bigram language-model baseline on an explicitly provided small text corpus. Deliver tokenization, smoothing, held-out log loss, greedy and seeded sampled outputs, and a README stating that a bigram model is not an LLM.',
      interview='Why does tokenization affect cost and context? Answer: segmentation changes sequence length. Why is decoding separate from training? Answer: the trained distribution can support several selection rules.',
      summary='LLMs assign conditional token probabilities. Tokenizer contracts, log-space evaluation, context accounting and decoding choices make their behavior concrete.',
      refs=[('Transformers text generation','https://huggingface.co/docs/transformers/llm_tutorial'),('Language models are unsupervised multitask learners','https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf')])

    author('nlp-generative','attention-and-pretraining',
      title='Attention and pretraining: causal shifts, masks and token loss',
      intro='Pretraining converts unlabeled sequences into prediction targets. Attention controls which context each prediction may read; target shifting and masking control what it must predict. These mechanics determine whether a training loss measures learning or accidental access to the answer.',
      objective='construct next-token inputs and targets, calculate a masked token loss and distinguish data, objective and architecture.',
      why='Large text collections often lack human task labels. Self-supervised objectives derive targets from the data itself, enabling reusable representations while creating opportunities for leakage through incorrect alignment or masks.',
      use='A domain language model may continue pretraining on licensed technical documents. Correct document boundaries, deduplication, held-out documents and loss masks are required before interpreting a decreasing training curve.',
      intuition='Give the model a prefix and ask for the next piece, not the same visible piece. Attention is the rule about what pages it may read; the objective is the answer sheet used to score its prediction.',
      theory='For causal next-token training, input tokens at positions zero through T-2 align with targets one through T-1. Some framework model classes perform that shift internally; doing it again skips tokens. A causal attention mask prevents looking ahead. Padding or prompt positions may have ignored loss labels while still serving as allowed context under the intended objective. Packed documents require an explicit boundary policy; concatenation can teach artificial cross-document transitions. Pretraining quality depends on corpus rights, deduplication, contamination control and domain coverage, not only architecture size. Useful large-model pretraining is a compute-intensive separate project, not demonstrated by a tiny tensor lab.',
      math=r'$L=-\frac{\sum_{i,t}m_{it}\log P(x_{i,t+1}\mid x_{i,\leq t})}{\sum_{i,t}m_{it}}$. Here m selects scored targets. The denominator counts valid target tokens rather than batches, sequences or padded positions.',
      symbols=r'i indexes sequences, t input positions, x token IDs, P predicted probabilities and m a zero/one loss mask. The context includes tokens through t; the target is at t+1. The total mask sum must be positive to define the average.',
      derive='Take a sequence with an end marker, remove its last token to form inputs and remove its first token to form targets. Align corresponding positions. Apply the causal attention mask before score normalization, compute target negative log probabilities, multiply by the loss mask, sum and divide by the valid-token count. Attention masks and loss masks solve different problems and should be tested separately.',
      numeric='For token IDs [2,5,7,3], inputs are [2,5,7] and targets [5,7,3]. If valid target losses are [1,2] and a padded loss is 100, mask [1,1,0] yields mean 1.5, not 103/3 and not 103.',
      code='''tokens=[2,5,7,3]; inputs=tokens[:-1]; targets=tokens[1:]
assert inputs==[2,5,7] and targets==[5,7,3]
losses=[1.,2.,100.]; mask=[1,1,0]
mean=sum(v*m for v,m in zip(losses,mask))/sum(mask)
assert mean==1.5''',
      numpy='''import numpy as np
allowed=np.tril(np.ones((3,3),dtype=bool))
assert not allowed[0,1] and allowed[2,0]
loss=np.array([[1.,2.,100.],[3.,100.,100.]])
mask=np.array([[1,1,0],[1,0,0]])
np.testing.assert_allclose((loss*mask).sum()/mask.sum(),2.)
assert mask.sum()==3''',
      framework=optional_example('PyTorch cross entropy can ignore selected labels. Flatten batch and time while preserving the vocabulary axis; this example supplies already aligned logits and targets.','''import torch
logits=torch.zeros(1,3,4)
targets=torch.tensor([[1,2,-100]])
loss=torch.nn.functional.cross_entropy(logits.reshape(-1,4),targets.reshape(-1),ignore_index=-100)
assert torch.allclose(loss,torch.log(torch.tensor(4.)))'''),
      output='The target-shift assertion prevents an off-by-one objective. The weighted mean combines valid tokens across sequences rather than giving short and long sequences equal weight unintentionally.',
      visual='raw documents -> tokenization / boundaries -> input-target shift -> causal model -> valid-token loss',
      practical='Inspect a decoded batch with target alignment before training. Track valid tokens, duplicate documents and data-source proportions. Hold out complete documents and record whether a model class shifts labels internally.',
      assumptions='The objective is causal next-token prediction and token boundaries are fixed. Loss masks are binary in the core calculation. There is at least one valid target.',
      advantages='Self-supervision obtains many training targets without manual class labels. Token-level objectives permit detailed diagnostics and comparable accounting within one tokenizer protocol.',
      limits='Text continuation can learn harmful correlations and does not ensure task alignment or factual accuracy. Corpus contamination can invalidate evaluation.',
      mistakes='Training to copy the current visible token, double shifting targets, confusing attention masks with ignored labels and averaging over padding can produce deceptively good or poorly scaled losses.',
      compare='Masked pretraining reconstructs selected corrupted positions. Supervised fine-tuning uses curated task responses. Preference optimization introduces comparative feedback beyond a plain next-token corpus objective.',
      exercise='Append one padded position with mask zero. Answer: the valid-token average must remain unchanged. Add this as an invariant test before introducing variable-length batches.',
      problem='Two batches have summed losses 6 and 4 with valid counts 3 and 1. What is the combined mean? Answer: (6+4)/(3+1)=2.5, not the unweighted average of batch means, which is three.',
      quiz='Can a token be visible context while excluded from the loss? A: yes; B: no. Answer A. Context access and target scoring are distinct masks.',
      project='Build a local next-token batch constructor with padding and document boundaries. Deliver decoded alignment tables, causal-mask tests, zero-valid-target rejection and token-weighted validation loss. An optional tiny model may test the pipeline, with compute and data limitations stated.',
      interview='Why inspect decoded targets? Answer: tensors can have valid shapes while teaching the wrong shift. Why weight validation by tokens? Answer: the stated objective averages scored tokens rather than batches.',
      summary='Pretraining correctness starts with data boundaries, target alignment and separate context/loss masks. Token-count denominators and contamination controls determine what the loss means.',
      refs=[('Transformers causal language modeling','https://huggingface.co/docs/transformers/tasks/language_modeling'),('PyTorch CrossEntropyLoss','https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html')])

if __name__=='__main__': run()
