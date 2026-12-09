from records import lesson,write
units=[]
def add(name,reference,**kw):units.append(lesson('data-tools-'+name,reference=reference,**kw))

add('joblib',[('Joblib persistence','https://joblib.readthedocs.io/en/latest/persistence.html')],intro='Joblib persists Python objects and can coordinate independent computations. Learn to round-trip a trusted numeric artifact and distinguish convenient caching from safe interchange.',intuition='A saved object is a snapshot of Python state under a particular software environment, not a universally portable document.',theory='dump writes an object and load reconstructs it. Joblib serialization uses pickle-related machinery and can execute code during loading, so never load artifacts from untrusted users or unknown downloads. Record the Python/library versions and schema alongside a model artifact. Compression trades CPU work against file size; it does not authenticate contents. Memory mapping can help read suitable uncompressed numerical artifacts without copying all data into each process, but not every object or compressed representation supports that workflow. Parallel and delayed schedule independent calls and return their results; backend selection, serialization and task size affect overhead. Small tasks may cost more to distribute than to compute. A cache key cannot account for undeclared changing external state unless you include it or invalidate deliberately. Use temporary files for a teaching round trip and validate a known prediction or array after loading.',code='''import joblib, numpy as np
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as directory:
    path = Path(directory)/"trusted.joblib"
    source = {"schema_version":1,"weights":np.array([1.,2.])}
    joblib.dump(source, path)
    restored = joblib.load(path)  # only this locally created trusted artifact
    assert restored["schema_version"] == 1
    np.testing.assert_array_equal(restored["weights"], [1.,2.])''',library='''from joblib import Parallel, delayed
def square(value): return value*value
results = Parallel(n_jobs=2, prefer="threads")(delayed(square)(x) for x in [3,1,2])
assert results == [9,1,4]''',result='A trusted local array survives the round trip exactly, and the parallel call returns input-ordered results [9,1,4]. No speedup is asserted.',reasoning='Three scalar square operations produce 9,1,4. Scheduling two workers changes resource use, not the mathematical result or the output’s input ordering.',exercise='Store a schema version and reject a loaded object with an unsupported version.',solution='Validate the metadata before using the payload, while remembering that metadata checks after load do not make an untrusted pickle safe.',solution_code='''artifact = {"schema_version":2,"weights":[1.,2.]}
def accept(artifact):
    if artifact.get("schema_version") != 1: raise ValueError("unsupported schema")
    return artifact["weights"]
try: accept(artifact)
except ValueError: pass
else: raise AssertionError("unsupported version accepted")''',quiz='Can schema validation after loading make an unknown joblib file safe to deserialize? A: yes; B: no.',explanation='Code execution can occur during deserialization before the validation runs. Trust must be established first.',mistakes='Do not load arbitrary uploads, promise cross-version compatibility or infer parallel speed from the number of workers.',application='Prepare a trusted model-artifact bundle with version metadata and a known-result smoke check.',limits='Joblib is Python-oriented and unsafe for untrusted serialization. Version metadata alone does not prove provenance or integrity.',compare='JSON is appropriate for simple interoperable metadata; Parquet suits typed tables; joblib is convenient for trusted Python object graphs.')

add('requests-and-apis',[('Requests quickstart','https://requests.readthedocs.io/en/latest/user/quickstart/')],intro='An HTTP client must distinguish request construction, network transport, HTTP status and response-data validation. Learn the Requests interface without calling a live external service.',intuition='A request is an addressed message; a successful delivery does not guarantee that the returned payload matches your data contract.',theory='requests.get accepts params for query values, headers for protocol metadata and timeout for bounded waiting. A connect/read timeout tuple is not a strict end-to-end wall-clock deadline. raise_for_status reports HTTP error statuses; response.json parses JSON but does not validate required fields or business meaning. Use a Session when connection reuse and shared configuration are appropriate, and close it. Do not embed secrets in URLs, commit credentials or print sensitive authorization headers. Pagination, rate limits and retry policy depend on the API contract. Retrying a read can still have cost; retrying a write can duplicate effects unless the provider guarantees idempotency. Verify TLS certificates rather than suppressing certificate errors. The examples construct prepared requests and synthetic Response objects offline, so they establish local encoding/parsing behavior only, not service availability or authentication.',code='''import requests
request = requests.Request("GET", "https://example.invalid/search", params={"q":"linear algebra","limit":2})
prepared = request.prepare()
assert prepared.method == "GET"
assert "q=linear+algebra" in prepared.url and "limit=2" in prepared.url
assert prepared.body is None''',library='''import requests, json
response = requests.Response(); response.status_code = 200
response._content = json.dumps({"rows":[{"id":"a"}]}).encode()
response.headers["Content-Type"] = "application/json"
response.raise_for_status()
payload = response.json()
assert isinstance(payload["rows"], list) and payload["rows"][0]["id"] == "a"
response.status_code = 429
try: response.raise_for_status()
except requests.HTTPError: pass
else: raise AssertionError("HTTP failure hidden")''',result='Query parameters are encoded locally, the synthetic JSON payload is parsed, and a synthetic 429 raises HTTPError. No request is sent to example.invalid.',reasoning='If a documented page size is 100 and there are 250 rows, at least three pages are required under that fixed-size pagination contract. The client still needs a stopping condition and duplicate-page detection.',exercise='Validate a parsed response before treating rows as records.',solution='Check the outer mapping and list type, then validate required fields for each item.',solution_code='''def row_ids(payload):
    if not isinstance(payload, dict) or not isinstance(payload.get("rows"), list):
        raise ValueError("rows array required")
    if not all(isinstance(r,dict) and isinstance(r.get("id"),str) for r in payload["rows"]):
        raise ValueError("string IDs required")
    return [r["id"] for r in payload["rows"]]
assert row_ids({"rows":[{"id":"a"}]}) == ["a"]
try: row_ids({"rows":"not rows"})
except ValueError: pass
else: raise AssertionError("malformed payload accepted")''',quiz='Does HTTP 200 alone prove a valid dataset schema? A: yes; B: no.',explanation='Status and payload contracts are distinct. Parse and validate data after checking transport/status behavior.',mistakes='Avoid unbounded calls, blind retries, disabled TLS verification and logging credentials. Do not describe synthetic response checks as live integration tests.',application='Design a contract-aware ingestion client with explicit pagination, schema and failure policies.',limits='The lesson intentionally performs no live HTTP or authentication. Synthetic Response objects do not validate network failures, provider limits or access rights.',compare='Requests is a synchronous client. Async clients can overlap waiting but still need the same status, schema, deadline and retry decisions.')

add('beautifulsoup-and-web-scraping',[('Beautiful Soup documentation','https://www.crummy.com/software/BeautifulSoup/bs4/doc/')],intro='Beautiful Soup parses HTML so extraction rules can refer to document structure rather than fragile text offsets. Practice on a local synthetic page and handle missing fields explicitly.',intuition='The parser builds a tree; selectors locate nodes, and extraction converts those nodes into records under a declared schema.',theory='BeautifulSoup accepts markup and a selected parser such as html.parser. Different parsers can repair malformed HTML differently, so specify and test the parser you use. select uses CSS selectors; find and find_all provide alternative tree searches. get_text extracts text, while get accesses an attribute without requiring that it exist. A selector that worked yesterday may fail after a source redesign; validate counts and required fields rather than returning an empty dataset silently. HTML parsing does not execute JavaScript, so dynamically loaded content may be absent from the response. Resolve relative URLs against a known base and reject unexpected schemes. Real collection requires authorization, respect for site terms, robots guidance, rate limits and privacy constraints; a parser does not grant permission. The offline examples demonstrate parsing only and make no claim about a live website’s availability or policies.',code='''from bs4 import BeautifulSoup
html = """<main><article class="course"><h2>Python</h2><a href="/python">Read</a></article>
<article class="course"><h2>SQL</h2></article></main>"""
soup = BeautifulSoup(html, "html.parser")
rows = []
for article in soup.select("article.course"):
    heading, link = article.find("h2"), article.find("a")
    rows.append((heading.get_text(strip=True), link.get("href") if link else None))
assert rows == [("Python","/python"),("SQL",None)]''',library='''from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
soup = BeautifulSoup('<a href="/lesson">Lesson</a>', "html.parser")
url = urljoin("https://example.invalid/catalog/", soup.a["href"])
assert url == "https://example.invalid/lesson"
assert urlparse(url).scheme == "https"''',result='Two records are extracted, and the missing SQL link remains None instead of causing an attribute error. A local relative link resolves to a complete HTTPS URL.',reasoning='Two article nodes produce two candidate records, but only one has a link. Link completeness is 1/2, not proof that the second course is absent.',exercise='Reject a page when required headings are missing rather than inventing labels.',solution='Check node presence before text extraction and report a structural mismatch.',solution_code='''from bs4 import BeautifulSoup
soup = BeautifulSoup('<article class="course"><a>Read</a></article>', "html.parser")
article = soup.select_one("article.course")
assert article.find("h2") is None
def title(article):
    node = article.find("h2")
    if node is None: raise ValueError("required heading missing")
    return node.get_text(strip=True)
try: title(article)
except ValueError: pass
else: raise AssertionError("missing heading hidden")''',quiz='Does parsing HTML execute a page’s JavaScript and fetch all dynamic data? A: yes; B: no.',explanation='Beautiful Soup parses the markup supplied; it is not a browser automation engine.',mistakes='Do not scrape without permission, assume stable CSS structure or concatenate unvalidated URL schemes. Empty output can indicate a broken selector.',application='Build a local HTML-to-records extractor with missing-field and selector-drift checks.',limits='Only synthetic offline markup is parsed. This is not a live scraper, and extracted text may still contain personal or copyrighted information.',compare='Use an official data export or API when available. HTML parsing is useful when authorized structured extraction from static markup is the appropriate source.')

add('sqlalchemy',[('SQLAlchemy unified tutorial','https://docs.sqlalchemy.org/en/20/tutorial/')],intro='SQLAlchemy separates SQL expression construction, connections and transaction boundaries. Learn the Core API using a local SQLite database without building an application service.',intuition='The engine manages database connectivity; a connection executes work; a transaction groups changes into an all-or-nothing unit.',theory='create_engine configures connectivity, but successful construction does not prove the remote database is reachable. engine.begin opens a connection and transaction, committing on normal exit and rolling back on an exception. text constructs a textual SQL statement with named bind parameters; execute passes values separately. Parameterization applies to values, not arbitrary identifiers or raw SQL fragments. SQLAlchemy 2-style code uses explicit connection execution rather than old connectionless patterns. Core expresses tables and statements directly; ORM adds mapped Python object state and session semantics. Neither layer repairs invalid SQL reasoning, missing constraints or a multiplying join. SQLite in-memory databases have connection-lifetime and pooling details, so do not extrapolate their behavior to a production PostgreSQL deployment. Close resources and inspect transaction outcomes with a second query.',code='''from sqlalchemy import create_engine, text
engine = create_engine("sqlite+pysqlite:///:memory:")
with engine.begin() as db:
    db.execute(text("CREATE TABLE records(id INTEGER PRIMARY KEY, value INTEGER)"))
    db.execute(text("INSERT INTO records VALUES (:id,:value)"), [{"id":1,"value":3},{"id":2,"value":5}])
with engine.connect() as db:
    rows = db.execute(text("SELECT id,value FROM records WHERE value > :threshold ORDER BY id"), {"threshold":3}).all()
assert [tuple(row) for row in rows] == [(2,5)]
engine.dispose()''',library='''from sqlalchemy import create_engine, text
engine = create_engine("sqlite+pysqlite:///:memory:")
with engine.begin() as db: db.execute(text("CREATE TABLE events(id INTEGER PRIMARY KEY)"))
try:
    with engine.begin() as db:
        db.execute(text("INSERT INTO events VALUES (1)"))
        raise ValueError("rollback this unit")
except ValueError: pass
with engine.connect() as db: assert db.execute(text("SELECT COUNT(*) FROM events")).scalar_one() == 0
engine.dispose()''',result='The committed query returns only (2,5). The deliberately failed transaction leaves zero rows, demonstrating rollback of that insert.',reasoning='Two inserted records become one filtered result for value greater than 3. A separate transaction inserts one row then rolls back, so its retained count is zero.',exercise='Use a named parameter for a suspicious-looking string and verify it is treated as data.',solution='Bind the string rather than building query text through formatting.',solution_code='''from sqlalchemy import create_engine, text
engine = create_engine("sqlite+pysqlite:///:memory:")
with engine.connect() as db:
    value = "A' OR 1=1 --"
    assert db.execute(text("SELECT :value"), {"value":value}).scalar_one() == value
engine.dispose()''',quiz='Does engine.begin normally commit after an exception exits the block? A: yes; B: no.',explanation='Its transaction context rolls back on exceptional exit; successful exit commits.',mistakes='Avoid legacy execute-on-engine examples, interpolated user values, forgotten transaction boundaries and assuming ORM use prevents logical query errors.',application='Write a small transactional import with a clear rollback test and parameterized values.',limits='The fixture validates local SQLite/Core behavior only. Database dialects, credentials, network failures and multi-user isolation require separate integration checks.',compare='sqlite3 is sufficient for a local standard-library example; SQLAlchemy offers consistent expression/connection abstractions across supported database dialects.')

add('csv-and-json',[('Python csv module','https://docs.python.org/3.12/library/csv.html'),('Python json module','https://docs.python.org/3.12/library/json.html')],intro='CSV and JSON are interchange formats with different structural and type contracts. Learn to quote fields correctly, preserve Unicode and reject values that cannot be represented by your chosen JSON policy.',intuition='CSV is a row-and-column text convention; JSON encodes nested values with explicit strings, numbers, arrays, objects, Booleans and null.',theory='Use csv.reader/DictReader and writer/DictWriter rather than splitting or joining on commas: fields can contain delimiters, quotes and newlines. Files should specify an encoding and use newline="" for the csv module’s newline handling. CSV fields are generally read as strings; conversion and missing-value semantics belong to your schema. json.dumps and loads serialize and parse structured values. Python’s default JSON encoder can allow NaN extensions, so allow_nan=False is appropriate when strict finite-number interchange is required. JSON object keys are strings and repeated keys can be ambiguous to consumers; reject duplicates when the contract requires uniqueness. JSON does not preserve arbitrary Python classes, tuples or datetime objects without a deliberate mapping. Pretty formatting helps review but does not replace schema validation. Never hand-build JSON with string concatenation or interpret a successful parse as proof of trusted content.',code='''import csv, io
stream = io.StringIO(newline="")
writer = csv.writer(stream)
writer.writerow(["name","note"])
writer.writerow(["Ada","comma, and quote: "+chr(34)+"yes"+chr(34)])
stream.seek(0)
rows = list(csv.DictReader(stream))
assert rows[0]["note"] == 'comma, and quote: "yes"'
assert rows[0]["name"] == "Ada"''',library='''import json
source = {"name":"café","values":[1,None,True]}
text = json.dumps(source, ensure_ascii=False, allow_nan=False)
assert json.loads(text) == source and "café" in text
try: json.dumps({"value":float("nan")}, allow_nan=False)
except ValueError: pass
else: raise AssertionError("non-finite JSON value accepted")''',result='A quoted comma/quote field round-trips intact. Unicode JSON round-trips with null/Boolean semantics, and strict encoding rejects NaN.',reasoning='One CSV record can contain a comma inside one quoted field without increasing its column count. Counting delimiters without parsing would produce the wrong schema.',exercise='Convert a CSV numeric field explicitly and reject a malformed quantity.',solution='Read strings first, then convert under the declared type contract.',solution_code='''import csv, io
rows = list(csv.DictReader(io.StringIO("""id,count
a,3
b,bad
""")))
assert int(rows[0]["count"]) == 3
try: int(rows[1]["count"])
except ValueError: pass
else: raise AssertionError("invalid quantity accepted")''',quiz='Does a CSV parser automatically know whether 001 is an ID or a quantity? A: yes; B: no.',explanation='Syntax parsing and domain schema are separate. Preserve text until the intended type is known.',mistakes='Do not split CSV on commas, concatenate JSON manually or export spreadsheet formulas from untrusted fields without a consumer-aware escaping policy.',application='Define a portable export contract with finite numbers, explicit missingness and round-trip fixtures.',limits='Parsing large untrusted documents requires size/resource limits. CSV formula interpretation belongs to downstream spreadsheet software, not the parser itself.',compare='Use CSV for simple tabular exchange and JSON for structured records. Use a typed columnar format when preserving table schema and analytical access matters.')

add('excel-and-parquet',[('Pandas I/O tools','https://pandas.pydata.org/docs/user_guide/io.html'),('Apache Arrow Parquet','https://arrow.apache.org/docs/python/parquet.html')],intro='Excel is a workbook-oriented format; Parquet is a typed columnar format for analytical data. Compare round trips while declaring optional engines and the fields that must be preserved.',intuition='Excel organizes human-facing sheets and cells; Parquet organizes typed columns that analytical tools can selectively read.',theory='Pandas to_excel/read_excel require a compatible engine such as openpyxl for xlsx. Specify sheet names and index handling deliberately. Spreadsheet display formatting does not necessarily equal the stored value, and formulas are not evaluated by every reader. Parquet writes typed column metadata and supports compression and column projection; pyarrow is one supported engine. A file can contain multiple row groups, which affect scanning but do not automatically make every query fast. Round-trip tests should check column order, identifiers, missingness and relevant dtypes rather than only row counts. Do not use a filename extension as proof of content type or safety. Converting a table cannot add missing provenance or guarantee that nested/timezone/category semantics are supported identically by every consumer. Inspect schema and test representative values before replacing a production interchange format.',code='''import pandas as pd
from io import BytesIO
source = pd.DataFrame({"id":pd.Series(["001","002"], dtype="string"),"count":pd.Series([1,None],dtype="Int64")})
buffer = BytesIO(); source.to_parquet(buffer, engine="pyarrow", index=False)
buffer.seek(0)
restored = pd.read_parquet(buffer, engine="pyarrow")
assert restored["id"].tolist() == ["001","002"]
assert restored["count"].isna().tolist() == [False,True]
assert str(restored["count"].dtype) == "Int64"''',library='''import pandas as pd
from io import BytesIO
source = pd.DataFrame({"id":["001","002"],"value":[2,4]})
workbook = BytesIO()
with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
    source.to_excel(writer, sheet_name="observations", index=False)
workbook.seek(0)
restored = pd.read_excel(workbook, sheet_name="observations", dtype={"id":"string"}, engine="openpyxl")
assert restored["id"].tolist() == ["001","002"]
assert restored["value"].tolist() == [2,4]''',result='Parquet preserves the nullable integer column in the tested pandas/pyarrow environment. Excel preserves the explicit text IDs when read with the declared dtype.',reasoning='A two-row, two-column file contains four logical cells. Reading one projected column returns two logical values; it does not imply exactly half the compressed bytes or half the elapsed time.',exercise='Read only one required Parquet column and assert the projected schema.',solution='Use the columns argument and inspect the returned column list.',solution_code='''import pandas as pd
from io import BytesIO
buffer = BytesIO()
pd.DataFrame({"id":["a","b"],"value":[2,4]}).to_parquet(buffer,index=False)
buffer.seek(0)
subset = pd.read_parquet(buffer, columns=["value"])
assert subset.columns.tolist() == ["value"] and subset["value"].tolist() == [2,4]''',quiz='Does Parquet column projection guarantee a fixed two-times speedup when selecting half the columns? A: yes; B: no.',explanation='Compression, metadata, storage, row groups and workload determine actual I/O and timing.',mistakes='Do not promise formula evaluation, universal dtype portability or benchmark numbers without measurement. Keep optional engine dependencies explicit.',application='Prepare a format comparison with expected IDs, missing-value counts and a schema-preservation checklist.',limits='Examples require openpyxl and pyarrow. They validate in-memory round trips, not untrusted workbook security or large remote storage performance.',compare='Excel supports human workbook workflows; Parquet supports typed analytical storage; CSV offers broad simple interoperability at the cost of weaker type preservation.')

if __name__=='__main__':write(units)
