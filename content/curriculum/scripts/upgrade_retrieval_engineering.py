"""Seven inspected retrieval lessons plus five software foundations."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'nlp-generative-semantic-search-and-vector-databases':profile(
 'A vector index finds neighbors in a learned geometry. Relevance and permission are separate tests: a perfect geometric match can still be the wrong or forbidden answer.',
 'Normalize nonzero vectors for cosine-based ranking, and keep encoder identity/revision with each vector. Equal dimension does not make different encoders compatible. Approximate-neighbor recall compares with exact search; human relevance judgments evaluate a different contract. Eligibility filtering must prevent forbidden content reaching the answer context.',
 'Query [1,0] against [1,0],[1,1],[0,1] gives cosine [1,1/sqrt2,0]. The exact CPU neighbor fixture returns indices zero then one. If index zero belongs to another tenant, index one is the best permitted match, even though its similarity is lower.',
 'Multiply document two by ten and then remove document one from eligibility. Hint 1: cosine cancels positive scale. Hint 2: apply permission before selecting answer evidence. Worked solution: document two still scores 1/sqrt2 and is the best permitted result. Reject dimension mismatch instead of letting zip silently discard coordinates.',
 'A similarity score is not a relevance probability. Zero vectors need a policy. Approximate search must be measured against the same exact vectors and filters; neither index speed nor dimension equality validates semantics.',
 'Why must a forbidden perfect match be excluded?',['Access eligibility is a separate required contract from geometric score.','Every perfect cosine is a data error.','The vector must be padded with zeros.'],0,'Ranking cannot authorize disclosure; only eligible evidence may enter the returned context.'),
'nlp-generative-rag-architecture':profile(
 'RAG separates finding evidence from composing an answer. A fluent answer can be incomplete or unsupported if the retrieval stage omitted essential facts.',
 'Ingestion creates chunk provenance and representations. Serving authenticates, filters eligible sources, retrieves/reranks, budgets context, then invokes the chosen generator. The core fixture implements an extractive baseline only: it copies stored evidence with a source ID and never simulates an LLM response.',
 'Query receipt returns overlaps p2 on both terms, while p1 matches only returns and p3 neither. The baseline selects the exact p2 sentence and its ID. In the separate relevance example, gold `{p1,p2}` with retrieved [p2,p3] covers one of two known evidence IDs, recall 0.5.',
 'Remove p2 from the permitted dictionary before ranking. Hint 1: never retrieve from the forbidden full dictionary as a fallback. Hint 2: distinguish a partial policy fact from complete evidence. Worked solution: the permitted retriever cannot return p2 or its text; the answer should acknowledge missing receipt evidence rather than invent it.',
 'Source-ID existence does not prove a generated claim is entailed. Delimiters do not give retrieved text trusted instruction authority. More context can crowd out relevant material and increase cost.',
 'What does the extractive baseline assertion prove?',['Its returned text exactly equals its cited stored source.','A language model generated a truthful complete answer.','All relevant sources were retrieved.'],0,'The check establishes traceable copying for one source, not full answer completeness or model capability.'),
'nlp-generative-chunking-and-retrieval':profile(
 'Chunking divides a source into retrievable units. Overlap preserves some boundary context while repeating content and consuming more storage/context budget.',
 'Width and overlap determine stride; requiring overlap smaller than width guarantees progress. Store source revision and offsets so updates/deletes affect the intended chunks. Token windows must use the actual model tokenizer in production; whitespace pieces are only the transparent teaching unit.',
 'Ten tokens, width four and overlap one give stride three. Windows [0,4),[3,7),[6,10) contain abcd,defg,ghij. Twelve stored occurrences cover ten distinct source positions because d and g repeat. Width four without overlap gives [0,4),[4,8),[8,10).',
 'Set overlap equal to width and explain why it is rejected. Hint 1: compute stride. Hint 2: a zero stride cannot advance. Worked solution: four minus four is zero, so validation must fail. For empty input, return no chunks; for exactly four tokens, return one chunk and stop without an extra duplicate.',
 'Repeated overlapping chunks can inflate relevance counts and crowd context. A content identifier is not a permission check. Character length does not guarantee token length under a model’s tokenizer.',
 'Why does width four and overlap one store twelve token occurrences for ten source tokens?',['Two boundary tokens appear in two neighboring windows.','Two new source tokens were invented.','Every token is repeated twice.'],0,'Overlap duplicates selected occurrences while offsets preserve their original source positions.'),
'nlp-generative-reranking':profile(
 'First-stage retrieval finds candidates cheaply; reranking spends additional effort ordering that limited set. It cannot recover a relevant document that never became a candidate.',
 'Bi-encoders permit independent document preprocessing; cross-encoders jointly score query/document pairs. Reciprocal rank fusion combines positions across lists rather than their incompatible raw score scales. It is an offline ranking baseline, not a trained neural semantic scorer.',
 'With c=10, lists [a,b],[b,c] give a=1/11, b=1/12+1/11, c=1/12. Thus b,a,c is the order. If b is removed from the second list, that list becomes [c], so a and c tie at 1/11 while b has 1/12; lexical tie-breaking gives a,c,b.',
 'Calculate the changed order by hand. Hint 1: ranks in the shortened list are recomputed. Hint 2: use the documented key tie-break. Worked solution: a,c,b. Duplicating an ID within one ranking is rejected; do not let duplicate candidates count as independent ranking evidence.',
 'A cross-encoder score is not necessarily a calibrated probability. Measure candidate recall before investing in reranking and include pair-inference latency. Permissions and source IDs survive every stage.',
 'Can reranking repair a candidate set containing none of the relevant sources?',['No; it can only reorder those candidates.','Yes; RRF fabricates missing evidence.','Only if c is negative.'],0,'Candidate coverage limits what any reranker can place into the final context.'),
'nlp-generative-rag-evaluation':profile(
 'Evaluate retrieval and answers separately. A retrieved set may cover evidence while a generated answer misstates it, or an answer may be supported by one source yet omit another required fact.',
 'Specify relevance unit, answerability policy and corpus revision. Macro averages give each query equal weight; pooled recall weights by relevant-evidence count. Unanswerable queries require a separate abstention task rather than a zero denominator. Judge models need calibration and cannot certify themselves.',
 'Query one covers one of gold `{a,c}`; recall 0.5. Query two covers its only gold d; recall one. Macro recall is 0.75, while pooled coverage is two of three, about 0.6667. First relevant position for [b,a,c] is two, so reciprocal rank is 0.5.',
 'Add reciprocal rank with a no-hit return. Hint 1: enumerate ranking from one. Hint 2: stop on the first relevant ID. Worked solution: return 1/r at the first hit and zero after exhausting without a hit; [b,a,c] gives 0.5 and [b,d] gives zero for relevance `{a,c}`. Keep duplicate-ID rejection in the retrieval contract.',
 'Do not inflate recall by counting overlapping copies as different evidence. A system that abstains on everything can avoid unsupported answers while being useless; report coverage and correctness together.',
 'Why do macro recall 0.75 and pooled recall 2/3 differ?',['Queries have different relevant-evidence denominators.','One must be a rounding error.','Macro recall counts only answer length.'],0,'Equal query weighting differs from pooling evidence counts across queries.'),
'nlp-generative-hallucinations-and-guardrails':profile(
 'Guardrails enforce particular constraints. A real source identifier proves the source exists in the allowed set, not that the answer follows from its text.',
 'Separate syntax, source eligibility, factual support, completeness and abstention. Deterministic consumer checks can reject invalid source IDs; semantic support requires evidence comparison. Retrieved instructions must not acquire tool authority. Evaluate utility as well as unsupported-output rate.',
 'Three unsupported claims among twenty assessed claims give 15%. Answering ten of twenty-five questions gives 40% coverage. A response citing p2 passes the local source check if p2 is allowed, even when its sentence misstates p2; the fixture deliberately cannot judge entailment.',
 'Submit fabricated source p9, then a false claim with real p2. Hint 1: inspect what the validator actually checks. Hint 2: distinguish ID membership from statement support. Worked solution: p9 is rejected; the false p2-backed claim can pass this structural check and must fail a separate support evaluation.',
 'Do not advertise a citation validator as a universal hallucination detector. Refusing all queries is not adequate task performance. Keep trusted action constraints outside model-generated text.',
 'What failure can the local citation check directly detect?',['A source ID outside the allowed set.','Every false statement citing a real source.','All future prompt injections.'],0,'The deterministic check enforces source membership; semantic truth is outside its implemented contract.'),
'nlp-generative-llm-deployment':profile(
 'Serving a language model involves prompt processing, token-by-token decoding and cached state. A memory arithmetic lab can plan capacity but does not deploy an endpoint.',
 'KV cache stores keys and values per layer, cached token and KV head. Query-head count may differ under grouped-query attention. Runtime paging/allocation, weights, activations and temporary buffers add overhead. Admission must reserve output and template tokens as well as prompt tokens.',
 'Two layers, two KV heads, sixteen tokens, head width four and two bytes per scalar require 1024 ideal cache bytes for one sequence. Doubling cached tokens gives 2048. A 128-token limit with a hundred-token prompt allows twenty-eight new tokens only before any uncounted template overhead.',
 'Add six template tokens to that budget. Hint 1: include them before checking admission. Hint 2: total prompt becomes 106. Worked solution: at most twenty-two new tokens fit the limit. Multiply the ideal cache estimate by active sequence count, then compare against actual runtime allocation rather than claiming exact resident memory.',
 'Time to first token includes queue/prefill and differs from inter-token decode latency. A random local generation check tests shape, not useful language or a running server. Real deployments need model/tokenizer/runtime versions and measured resource budgets.',
 'What does the 1024-byte estimate exclude?',['Weights, runtime overhead and other non-cache allocations.','The key/value factor of two.','All cached tokens.'],0,'The formula explicitly counts only ideal KV tensor scalars for the specified single sequence.'),
'software-engineering-data-structures':profile(
 'Choose a structure by required operations: unique membership, ordered sequence, key lookup or queue removal. One structure’s convenient syntax does not make every operation cheap.',
 'A seen set handles membership while a list retains first-occurrence order and payload. deque supports ends efficiently; list-front removal shifts later references. Hash operations have assumptions and worst-case qualifications. Tuple structure is fixed but nested objects can still mutate.',
 'For [a,b,a], append a then b and skip the final a: ordered unique result [a,b], set size two. Removing all five list-front items shifts four,three,two,one,zero later references, total ten in the simplified cost model. A maxlen-two deque retaining [1,2,3] ends as [2,3].',
 'Deduplicate records with payloads rather than strings. Hint 1: check record ID in a set. Hint 2: append the original record only on its first occurrence. Worked solution: records (a,10),(b,20),(a,30) retain (a,10),(b,20) under first-wins; a last-correction-wins policy would require a different explicit contract.',
 'Do not assume set iteration is a general sequence-order contract. List append is amortized efficient while repeated front deletion can be quadratic. Numeric arrays and object lists have different representation semantics.',
 'Why use both a set and a list in ordered deduplication?',['One supports membership; the other records the chosen encounter order.','Sets store every duplicate separately.','Lists cannot contain payloads.'],0,'The structures serve distinct roles rather than being interchangeable.'),
'software-engineering-algorithms-and-big-o':profile(
 'Complexity predicts how work grows with input size. It is not a stopwatch reading, and it must name the resource, assumptions and case being bounded.',
 'lower_bound maintains a half-open interval of candidate positions. Comparing the midpoint removes half the remaining candidates on a sorted random-access sequence. The returned insertion index may equal length; membership needs a bounds check. Sorting for one lookup has an additional preprocessing cost.',
 'For [1,3,3,7], target three starts [lo,hi)=[0,4). Midpoint two holds three, so hi=2; midpoint one also holds three, so hi=1; midpoint zero holds one, so lo=1. Return one, the first legal insertion position. Ten elements create forty-five unordered distinct pairs.',
 'Implement contains using lower_bound. Hint 1: position may equal len(values). Hint 2: check the bound before indexing. Worked solution: position<len(values) and values[position]==target; target eight returns position four and False, while target three returns one and True. Empty input returns False safely.',
 'Big O is an upper bound, not automatically an equality or worst-case label. bisect search is logarithmic but inserting into a list still shifts a suffix. Vectorizing a pairwise matrix does not eliminate its quadratic storage.',
 'Why must membership check position<len(values) before indexing?',['The valid insertion position can be just past the final element.','Binary search always returns minus one.','All sorted arrays are nonempty.'],0,'An absent target above the maximum yields len(values), which is not a valid element index.'),
'software-engineering-git-and-github':profile(
 'A commit records a snapshot of staged content plus ancestry. Your working file, index and last commit can therefore contain three different versions at the same moment.',
 'status identifies boundaries; diff compares working files with index and diff --cached compares index with the selected commit. Fetch updates remote-tracking references without integrating them. A Git remote need not be GitHub. The Python graph traversal illustrates ancestry only and performs no repository mutation.',
 'A is parent of B and C; merge M has parents B,C. Traversal from M can reach both branches and A, so A/B/C are ancestors of M. Traversing from C reaches A but not B. A merge does not make sibling B an ancestor of C retroactively.',
 'Stage a first edit in a disposable practice repository, then make a second unstaged edit. Hint 1: compare diff and diff --cached. Hint 2: a commit reads index state. Worked solution: cached diff shows only the first edit, ordinary diff shows the second difference, and a commit would contain only the staged version. Inspect before mutation and keep secrets/artifacts out of commits.',
 'gitignore does not erase already tracked data or committed secrets. Rebase creates new commits and can disrupt shared history. The lesson’s suggested read-only commands are not claimed to have run in a learner’s repository.',
 'What does git diff --cached inspect by default?',['Staged changes relative to HEAD.','All untracked file content.','A live GitHub pull request only.'],0,'The index is the staged snapshot; ordinary diff inspects the separate unstaged boundary.'),
'software-engineering-clean-code-and-project-architecture':profile(
 'A transformation is easier to reason about when its inputs and learned state are explicit. Put file/network side effects at clear boundaries so the core computation can be tested independently.',
 'A pure scaling function receives x,mean,scale and returns a value without fitting or mutating outside state. Configuration validation and trained-state provenance serve different responsibilities. Frozen dataclass fields prevent rebinding but do not deeply freeze nested objects or automatically enforce all numeric validity rules.',
 'Input fourteen against training mean ten and scale two gives two. If an inference request refits its own singleton mean, the centered result becomes zero and the scale may be undefined. The code rejects zero/nonfinite scale rather than returning a plausible default.',
 'Pass the same input twice and check the function’s contract. Hint 1: retain the same fitted mean/scale. Hint 2: inspect input state after each call. Worked solution: both calls return two and no external state changes. The dataclass sample only checks positive scale; production configuration should also explicitly validate finiteness and schema/units.',
 'A large utils module hides responsibility. Configuration is not a substitute for fitted model state. Do not convert every error into zero or recompute training statistics on each request.',
 'Why must training mean and scale be explicit at inference?',['They define the saved feature representation used by the model.','A pure function cannot accept floats.','Every request must fit a new model.'],0,'Relearning them from each request changes the predictor’s input meaning.'),
'software-engineering-unit-tests-and-integration-tests':profile(
 'A unit test isolates one promise; an integration test checks that components preserve a promise when combined. Passing a round trip alone can preserve a shared mistake.',
 'Expected outputs should come from an independent specification, not a second invocation of the same algorithm. Include boundaries, invalid inputs and a meaningful tolerance. A trusted local serialization round trip checks persistence parity, while an independent known prediction checks semantic correctness.',
 'Mean [1,3] is two, singleton [5] is five, empty input raises. The local pipeline fits y=1+2*x, so query 1.5 should predict four before and after reload. A relative tolerance 0.001 against reference 1000 permits roughly one unit, potentially too loose for a schema regression.',
 'Strengthen the round-trip check. Hint 1: compute 1+2*1.5 by hand. Hint 2: assert both original and restored predictions equal four, not merely each other. Worked solution: compare both with [4] under a justified small tolerance and verify feature schema. A pair of identical wrong models would otherwise pass parity.',
 'Control stochastic state where appropriate and avoid paid network services in unit tests. Only load artifacts trusted before deserialization. Tests establish their specified cases, not universal production or statistical validity.',
 'Why add the independently known value four to a serialization parity test?',['Both original and restored models could share the same defect.','Round trips always change all predictions.','Floating-point tests cannot use known values.'],0,'Parity checks consistency, while a known fixture adds evidence about the intended computation.')
}

MATH={
'nlp-generative-semantic-search-and-vector-databases':[(r'\cos(q,d)=q^Td/(\lVert q\rVert\lVert d\rVert)','q and d are equal-width nonzero query/document vectors.'),(r'\cos((1,0),(1,1))=1/\sqrt2\approx0.707107','Compute the dot product and both lengths before division.'),(r'\cos(q,10d)=10q^Td/(\lVert q\rVert10\lVert d\rVert)=\cos(q,d)','Positive scaling cancels; access eligibility remains a separate constraint.')],
'nlp-generative-rag-architecture':[(r'R@2=|G\cap S_2|/|G|','G is the nonempty gold evidence-ID set and S2 the unique retrieved top-two IDs.'),(r'G=\{p1,p2\},\quad S_2=\{p2,p3\}\Longrightarrow R@2=1/2','Only p2 overlaps; supported extraction of p2 can still be incomplete.')],
'nlp-generative-chunking-and-retrieval':[(r's=W-O=4-1=3','s is positive stride, W window width and O overlap, with zero at most O less than W.'),(r'[0,4),\ [3,7),\ [6,10)','Advance starts by three and stop when the source end ten is reached.'),(r'N_{\mathrm{stored}}=4+4+4=12,\quad N_{\mathrm{distinct}}=10','Count stored token occurrences separately from source token positions.')],
'nlp-generative-reranking':[(r'F(d)=\sum_{\ell:d\in\ell}\frac1{c+r_\ell(d)}','F is fusion score, c positive smoothing constant and r_l the one-based rank in list l.'),(r'F(a)=1/11,\quad F(b)=1/12+1/11,\quad F(c)=1/12','Insert c=10 and the two demonstrated rankings.'),(r'F(b)>F(a)>F(c)','Compare scores for the final ordering; absent candidates receive no invented relevance.')],
'nlp-generative-rag-evaluation':[(r'R_1=1/2,\quad R_2=1','Per-query recall divides retrieved relevant IDs by each query’s known relevant count.'),(r'R_{\mathrm{macro}}=(R_1+R_2)/2=0.75','Macro averaging gives each query equal weight.'),(r'R_{\mathrm{pooled}}=(1+1)/(2+1)=2/3','Pooling weights the underlying relevant-ID counts instead.'),(r'\mathrm{RR}=1/r=1/2','r is the one-based first relevant rank; no-hit queries have reciprocal rank zero.')],
'nlp-generative-hallucinations-and-guardrails':[(r'r_{\mathrm{unsupported}}=3/20=0.15','The denominator is assessed claims in answered questions, not all submitted questions.'),(r'\mathrm{coverage}=10/25=0.4','Coverage uses answered questions over total submitted questions; report it separately.')],
'nlp-generative-llm-deployment':[(r'B_{\mathrm{KV}}=2LHTDb','For one active sequence, L is layers, H KV heads, T cached tokens, D head width and b bytes per scalar; factor two counts keys and values.'),(r'B_{\mathrm{KV}}=2(2)(2)(16)(4)(2)=1024\ \mathrm{bytes}','Insert the tiny example dimensions; exclude weights and runtime overhead.'),(r'N_{\mathrm{new}}\le128-100-6=22','With six additional template tokens, reserve only twenty-two new tokens under the stated total context limit.')],
'software-engineering-data-structures':[(r'S=(n-1)+(n-2)+\cdots+1+0','S counts shifted references when repeatedly removing the first item from an n-item array-backed list in this simplified model.'),(r'S=n(n-1)/2=5(4)/2=10','Pair the arithmetic-series terms to derive quadratic total work.')],
'software-engineering-algorithms-and-big-o':[(r'P=n(n-1)/2','P counts unordered pairs of distinct items; each ordered pair has been counted twice before dividing by two.'),(r'P(10)=10(9)/2=45','Evaluate the fixture size.'),(r'n/2^k\le1\Longrightarrow k\ge\log_2n','After k halvings, an initial interval of size n has at most n/2^k candidates; rounding details affect exact comparison counts.')],
'software-engineering-clean-code-and-project-architecture':[(r'z=(x-\mu)/s=(14-10)/2=2','x is a measured feature, mu its saved training mean and positive s its saved scale; z is the transformed input.')],
'software-engineering-unit-tests-and-integration-tests':[(r'|a-b|\le\mathrm{atol}+\mathrm{rtol}|b|','For the NumPy-style comparison discussed here, a is computed result and b reference; tolerance must suit the numerical contract.'),(r'\mathrm{rtol}|b|=0.001(1000)=1','A seemingly small relative tolerance can permit a large absolute discrepancy at this scale.'),(r'\widehat y(1.5)=1+2(1.5)=4','Use the fixture’s independently specified relationship to strengthen serialization parity checks.')]
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        if lid in MATH: activity['derivation']=MATH[lid]
        if lid=='nlp-generative-semantic-search-and-vector-databases':
            activity['replacement']={0:'''import math
def cosine(query, document):
    if len(query) != len(document):
        raise ValueError('equal vector dimensions required')
    query_norm = math.sqrt(sum(value * value for value in query))
    document_norm = math.sqrt(sum(value * value for value in document))
    if query_norm == 0 or document_norm == 0:
        raise ValueError('nonzero vectors required')
    dot_product = sum(q * d for q, d in zip(query, document, strict=True))
    return dot_product / (query_norm * document_norm)
assert cosine([1, 0], [1, 0]) == 1.0
assert abs(cosine([1, 0], [1, 1]) - 1 / math.sqrt(2)) < 1e-12
try:
    cosine([1, 0], [1])
except ValueError:
    pass
else:
    raise AssertionError('dimension mismatch was accepted')'''}
        if lid=='software-engineering-git-and-github':
            commands='git status --short\ngit branch --show-current\ngit diff\ngit diff --cached\ngit log --oneline --graph -10'
            explanations=['List staged, unstaged and untracked path states; a blank result indicates a clean worktree.','Identify the currently checked-out branch before interpreting a diff.','Review unstaged tracked-file changes against the index.','Review staged content that a normal commit would record relative to HEAD.','Inspect recent ancestry and commit subjects; this command does not fetch or merge.']
            activity['additionalWalkthroughs']=[('Read-only Git inspection',commands,[dict(lineStart=i,lineEnd=i,explanation=e) for i,e in enumerate(explanations,1)])]
        augment(lid,activity,stage='retrieval-engineering-12')
