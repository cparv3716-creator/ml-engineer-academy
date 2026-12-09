from records import lesson,write

REF=[('Python 3.12 classes tutorial','https://docs.python.org/3.12/tutorial/classes.html')]
units=[]
def add(name,**kw):units.append(lesson('python-'+name,reference=kw.pop('reference',REF),**kw))

add('oop-classes-and-objects',
 intro='A class defines a kind of object; an instance holds the state of one particular object. Learn to package a running numerical summary without accidentally sharing one experimentâ€™s data with another.',
 intuition='A class is a blueprint for behavior, while each instance is a separate notebook of values. Calling an instance method supplies that instance as self.',
 theory='`class RunningMean:` creates a class object. Calling it constructs an instance and initializes it through `__init__`; initialization should establish a valid state. `self.total` is an instance attribute, whereas a list assigned in the class body is shared through the class unless shadowed. Methods are functions accessed through an instance: Python binds the instance to the first parameter. Choose methods for behavior that depends on object state, and ordinary functions for stateless transformations. An invariant is a relationship that should remain true after every public operation: here count is nonnegative and total is the sum of the accepted observations. Avoid changing one field without its companion. Objects do not automatically copy their inputs, validate types or persist to disk. Two names may refer to the same instance; mutation through either name changes the same object. Start with one small responsibility rather than a hierarchy of classes.',
 code='''class RunningMean:
    def __init__(self):
        self.total = 0.0
        self.count = 0
    def add(self, value):
        self.total += value
        self.count += 1
    def mean(self):
        if self.count == 0:
            raise ValueError("no observations")
        return self.total / self.count
a, b = RunningMean(), RunningMean()
a.add(2); a.add(6)
assert a.mean() == 4 and b.count == 0
alias = a
alias.add(4)
assert a.count == 3 and a.mean() == 4''',
 library='''from dataclasses import dataclass, field
@dataclass
class Experiment:
    name: str
    losses: list[float] = field(default_factory=list)
a, b = Experiment("a"), Experiment("b")
a.losses.append(0.2)
assert a.losses == [0.2] and b.losses == []''',
 result='The running mean is 4 after values 2, 6 and 4. The second accumulator remains empty. The dataclass instances have independent loss lists.',
 reasoning='The total of 2 and 6 is 8; with count 2, the mean is 8/2 = 4. Adding 4 changes total to 12 and count to 3, preserving mean 4.',
 exercise='Create a bounded counter whose increment method rejects negative increments without changing its state.',solution='Validate the increment before mutation. Rejected operations must leave the invariant intact.',
 solution_code='''class Counter:
    def __init__(self): self.value = 0
    def add(self, amount):
        if amount < 0: raise ValueError("nonnegative amount required")
        self.value += amount
c = Counter(); c.add(3)
try: c.add(-2)
except ValueError: pass
assert c.value == 3''',
 quiz='Where should per-experiment mutable observations be initialized? A: once in the class body; B: separately for each instance.',explanation='B avoids sharing mutable state between experiments. default_factory provides the same independence in a dataclass.',
 mistakes='Do not put a mutable history list on the class when each instance needs its own history. Do not confuse an alias with a copy, or expect printing an object to reveal all its invariants.',
 application='Represent one experiment or streaming statistic with explicit state transitions.',limits='Object organization is not concurrency control. Simultaneous updates need synchronization, and a class does not make a numerical algorithm correct.',compare='A function and a dictionary are sufficient for simple stateless work. A dataclass reduces record boilerplate; an ordinary class is useful when behavior must preserve an invariant.')

add('inheritance-and-polymorphism',
 intro='Inheritance reuses and extends a class contract; polymorphism lets different implementations respond to the same operation. Build interchangeable prediction rules without branching on every concrete class name.',
 intuition='A caller asks every model for predict(x). It cares about the promised result, not which class supplied the method.',
 theory='A subclass inherits attribute lookup from its base classes and can override a method by defining the same name. `super()` follows the method resolution order; it is not simply a textual parent name. A subclass must preserve the usable contract of the base: accepted inputs, result meaning and relevant failure behavior. Python also supports duck typing: unrelated classes can provide the same operation without sharing a base. Distinguish substitutability from code reuse. A constant predictor and a linear predictor may both implement a scalar prediction contract; a class that returns a filename instead of a number breaks it even if it inherits the expected base. Prefer composition when an object has a collaborator, rather than asserting an artificial is-a relationship. Multiple inheritance requires careful cooperative method signatures and is unnecessary for this example. Test each implementation with the same behavioral checks, then add its own special cases.',
 code='''class Predictor:
    def predict(self, x): raise NotImplementedError
class Constant(Predictor):
    def __init__(self, value): self.value = value
    def predict(self, x): return self.value
class Linear(Predictor):
    def __init__(self, slope, intercept):
        self.slope, self.intercept = slope, intercept
    def predict(self, x): return self.slope * x + self.intercept
models = [Constant(3), Linear(2, 1)]
assert [model.predict(4) for model in models] == [3, 9]''',
 library='''from typing import Protocol
class SupportsPredict(Protocol):
    def predict(self, x: float) -> float: ...
class Double:
    def predict(self, x: float) -> float: return 2 * x
def evaluate(model: SupportsPredict, x: float) -> float:
    return model.predict(x)
assert evaluate(Double(), 3) == 6''',result='The same call produces 3 for the constant implementation and 9 for the linear implementation. A structurally compatible Double works without inheritance.',reasoning='At input 4 the linear rule computes 2*4+1=9. A constant rule ignores the feature and returns 3; both outputs satisfy the scalar-result contract.',exercise='Compose a predictor with an output-clipping wrapper rather than changing the underlying model.',solution='Store the wrapped predictor and delegate before applying the bound.',solution_code='''class Double:
    def predict(self, x): return 2*x
class Clipped:
    def __init__(self, model, maximum):
        self.model, self.maximum = model, maximum
    def predict(self, x): return min(self.maximum, self.model.predict(x))
assert Clipped(Double(), 5).predict(4) == 5''',quiz='Must two objects inherit from the same class to support the same caller? A: yes; B: no.',explanation='Duck typing and structural protocols allow compatible behavior without a shared implementation base.',mistakes='Do not replace a base method with an incompatible return meaning. Avoid long isinstance chains that reproduce dispatch. Do not use inheritance merely because two classes both contain a list.',application='Implement interchangeable scorers or prediction adapters with a consistent input/output contract.',limits='A Protocol is primarily a static checking interface, not proof that an implementation behaves correctly. Behavioral tests remain necessary.',compare='Inheritance shares implementation; composition delegates; structural typing describes capability. Choose the smallest relationship that expresses the actual contract.')

add('encapsulation-and-abstraction',intro='Encapsulation protects an objectâ€™s invariants through a deliberate public interface. Abstraction specifies useful operations while hiding details callers do not need.',intuition='A validated property is a guarded door to state; an abstract method is a promise that subclasses must fulfill.',theory='A leading underscore marks an internal convention, not an access-security barrier. Double-leading-underscore names are mangled to reduce accidental subclass collisions; they do not encrypt or protect secrets. A property routes attribute access through methods and can validate assignments while preserving a simple interface. Validate before modifying state so an exception does not leave a partial update. `ABC` and `abstractmethod` prevent instantiation until abstract methods have implementations, but they cannot establish semantic correctness. A well-chosen abstraction describes what a caller needs, such as transform(values), without dictating storage or algorithms. Avoid getters and setters that merely expose every internal field without preserving any invariant. Prefer a small interface whose operations can be explained and tested. Encapsulation is particularly useful when invalid values would otherwise propagate silently through a model pipeline.',code='''class Threshold:
    def __init__(self, value): self.value = value
    @property
    def value(self): return self._value
    @value.setter
    def value(self, value):
        if not 0 <= value <= 1: raise ValueError("probability required")
        self._value = value
t = Threshold(0.5)
try: t.value = 2
except ValueError: pass
assert t.value == 0.5''',library='''from abc import ABC, abstractmethod
class Transformer(ABC):
    @abstractmethod
    def transform(self, values): pass
class Doubler(Transformer):
    def transform(self, values): return [2*x for x in values]
assert Doubler().transform([1, 3]) == [2, 6]
try: Transformer()
except TypeError: pass
else: raise AssertionError("abstract class instantiated")''',result='An invalid threshold assignment raises ValueError and leaves 0.5 intact. The concrete transformer returns [2, 6]; its abstract base cannot be instantiated.',reasoning='The allowed closed interval is from 0 to 1. Values 0 and 1 are boundaries; 2 lies outside. Validation must occur before overwriting the previous 0.5.',exercise='Expose a nonnegative batch size as a read-only property after construction.',solution='Accept and validate the value in initialization, then omit a property setter.',solution_code='''class Batch:
    def __init__(self, size):
        if type(size) is not int or size <= 0: raise ValueError("positive integer required")
        self._size = size
    @property
    def size(self): return self._size
b = Batch(4)
assert b.size == 4
try: b.size = 8
except AttributeError: pass
else: raise AssertionError("read-only property changed")''',quiz='Does an underscore prevent external code from reading an attribute? A: yes; B: no.',explanation='An underscore communicates a convention. Python-level naming conventions are not confidentiality controls.',mistakes='Do not claim that name mangling protects credentials. Reject invalid updates before mutation. Avoid abstractions so broad that callers cannot tell what a result means.',application='Guard pipeline configuration and expose stable transformation interfaces while implementations evolve.',limits='Public properties cannot prevent intentional access to internal attributes. Abstract methods enforce implementation presence, not accuracy.',compare='A plain public attribute is suitable when no invariant needs guarding. A property validates or computes access; an abstract base defines required operations.')

add('decorators',intro='A decorator receives a callable and returns a callable, often adding behavior around a function call. Use decorators to make a cross-cutting policy visible without changing the functionâ€™s core calculation.',intuition='A wrapper is an envelope around a function: inspect arguments, call the original, then handle its result.',theory='`@decorator` above a definition is approximately the rebinding `function = decorator(function)`. Decoration happens when the definition executes, while wrapper code runs when the decorated function is called. A transparent wrapper forwards positional and keyword arguments and returns the original result. `functools.wraps` copies useful metadata and provides __wrapped__ for introspection. Stacked decorators are applied from the inside outward; call order may differ from a casual top-to-bottom reading. A decorator that caches results changes state and memory usage; its keys must be hashable and its function must tolerate reuse of prior results. Avoid automatic retries around non-idempotent writes. Exceptions should propagate unless the wrapper has a deliberate handling contract. Decorating an async function with a synchronous wrapper can break awaiting and timing assumptions; use an async-aware wrapper when required.',code='''from functools import wraps
def require_nonnegative(function):
    @wraps(function)
    def wrapper(value):
        if value < 0: raise ValueError("nonnegative value required")
        return function(value)
    return wrapper
@require_nonnegative
def squared(value):
    """Square one value."""
    return value*value
assert squared(3) == 9 and squared.__name__ == "squared"
try: squared(-1)
except ValueError: pass
else: raise AssertionError("negative value accepted")''',library='''from functools import lru_cache
calls = []
@lru_cache(maxsize=8)
def square(value):
    calls.append(value)
    return value*value
assert square(4) == square(4) == 16
assert calls == [4]
square.cache_clear()
assert square.cache_info().currsize == 0''',result='The validation wrapper preserves squaredâ€™s name and result. Two identical cached calls perform the underlying computation once, then cache_clear releases the entries.',reasoning='Two requests for the same key produce one computation and one cache hit. The cache has one entry until cleared; the maximum size 8 is a limit, not a preallocated count.',exercise='Write a decorator that records call count while forwarding keyword arguments and return values.',solution='Keep a counter on the wrapper and forward *args and **kwargs; preserve metadata with wraps.',solution_code='''from functools import wraps
def counted(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return fn(*args, **kwargs)
    wrapper.calls = 0
    return wrapper
@counted
def add(a, b=1): return a+b
assert add(2, b=3) == 5 and add.calls == 1''',quiz='When is the decorator itself applied? A: only after the first call; B: when the definition executes.',explanation='The wrapper is constructed at definition time and invoked at later call time.',mistakes='Do not forget to return the wrapped result. Do not cache a function whose output depends on changing external state without an invalidation policy. Preserve exceptions and keyword arguments.',application='Add validation, bounded caching or instrumentation to pure feature calculations.',limits='Wrappers add indirection and can hide expensive policies. The teaching call counter is not thread-safe, and caching retains arguments/results.',compare='A direct helper call is clearer for a one-off transformation. Decorators are suitable when the same surrounding policy applies consistently to multiple callables.',reference=[('functools wraps and lru_cache','https://docs.python.org/3.12/library/functools.html')])

add('type-hints',intro='Type hints describe interfaces for readers, editors and static checkers. They help catch incompatible data shapes before execution, but they do not replace runtime input validation.',intuition='An annotation is a contract written beside a name, not an automatic guard attached to its value.',theory='Function annotations describe parameters and return values. `list[float]` expresses a homogeneous list contract; `float | None` permits a missing value that callers must handle. Static checking can narrow a union after an explicit None check. A TypedDict describes required keys for a mapping without constructing a special runtime container. Prefer abstract interfaces such as Sequence when callers need only indexing and length, rather than demanding a mutable list. Avoid using Any simply to silence a meaningful mismatch: it opts out of checks. Runtime CSV and API data still arrive as untrusted strings or objects and require validation at the boundary. Annotations do not verify array dimensions, units, distribution assumptions or model accuracy. Document these separately. Use precise names and narrow return types so downstream code knows whether an operation can fail or return no value.',code='''from collections.abc import Sequence
def average(values: Sequence[float]) -> float:
    if not values: raise ValueError("empty input")
    return sum(values)/len(values)
assert average((2.0, 4.0)) == 3.0
def safe_label(value: str | None) -> str:
    return "unknown" if value is None else value.strip()
assert safe_label(None) == "unknown"''',library='''from typing import TypedDict
class Run(TypedDict):
    name: str
    loss: float
def summary(run: Run) -> str:
    return f"{run['name']}:{run['loss']:.2f}"
assert summary({"name":"baseline", "loss":0.25}) == "baseline:0.25"
def annotated(value: int) -> int: return value
assert annotated("annotations are not enforcement") == "annotations are not enforcement"''',result='The mean is 3.0 and the formatted run is baseline:0.25. The deliberately wrong-type call executes, demonstrating absence of runtime enforcement; a static checker should flag that call.',reasoning='For 2.0 and 4.0, the sum is 6.0 and the count is 2, producing 3.0. The type float describes representation, not whether the values are measured in milliseconds or seconds.',exercise='Parse an external string into a positive integer with an annotated boundary function.',solution='Convert explicitly, then validate the range before returning a precisely typed result.',solution_code='''def positive_count(text: str) -> int:
    count = int(text)
    if count <= 0: raise ValueError("positive count required")
    return count
assert positive_count("3") == 3
for text in ["0", "bad"]:
    try: positive_count(text)
    except ValueError: pass
    else: raise AssertionError("invalid external value accepted")''',quiz='Does annotating a parameter int reject a string automatically? A: yes; B: no.',explanation='Annotations are metadata. Runtime validation or a separate checker supplies enforcement in its own context.',mistakes='Do not confuse Optional with an optional argument default. Do not hide schema errors behind Any. Distinguish a runnable illustration from a static-checker-clean example.',application='Document feature-processing boundaries and validate external configuration before numerical code uses it.',limits='Static types do not prove correct units, array shapes or absence of missing values. The lesson demonstrates runtime semantics; it does not claim a type-checker run.',compare='Docstrings explain meaning; annotations express machine-readable interfaces; runtime checks validate actual input. Use them together.',reference=[('Python typing','https://docs.python.org/3.12/library/typing.html')])

add('logging',intro='Logging records operational events with severity and context. It allows a caller to choose destinations and verbosity without replacing every diagnostic statement in library code.',intuition='A logger emits an event, a level gate decides whether it matters, and a handler sends it to a destination.',theory='Get a named logger with logging.getLogger(__name__) in reusable modules. DEBUG, INFO, WARNING, ERROR and CRITICAL indicate increasing severity, not success percentages. A logger and its handlers can each filter records by level. Records may propagate to ancestor loggers, so installing duplicate handlers at multiple levels can duplicate output. Configure handlers at the application entry point rather than on import in each module. Parameterized messages such as logger.info("rows=%s", count) defer formatting until needed; avoid constructing expensive diagnostic values unless enabled. logger.exception inside an except block includes traceback information and should describe a failure that matters. Never log credentials, private rows or access tokens merely to aid debugging. Structured fields require a chosen formatter or logging system; an arbitrary dictionary message is not automatically a stable JSON event schema.',code='''import io, logging
stream = io.StringIO()
logger = logging.getLogger("lesson.pipeline")
logger.handlers.clear(); logger.propagate = False
logger.setLevel(logging.INFO)
handler = logging.StreamHandler(stream)
handler.setFormatter(logging.Formatter("%(levelname)s:%(message)s"))
logger.addHandler(handler)
logger.debug("hidden")
logger.info("rows=%s", 3)
assert stream.getvalue() == "INFO:rows=3\\n"
logger.removeHandler(handler); handler.close()''',library='''import io, logging
stream = io.StringIO()
logger = logging.getLogger("lesson.error")
logger.handlers.clear(); logger.propagate = False
logger.setLevel(logging.ERROR)
handler = logging.StreamHandler(stream); logger.addHandler(handler)
try: int("invalid")
except ValueError: logger.exception("configuration failed")
assert "configuration failed" in stream.getvalue()
assert "ValueError" in stream.getvalue()
logger.removeHandler(handler); handler.close()''',result='INFO:rows=3 is captured with one newline; DEBUG is filtered. The second block captures a traceback containing ValueError without relying on an exact platform-dependent filename.',reasoning='With an INFO threshold, one DEBUG event and one INFO event produce one emitted record. Raising a handler threshold can suppress a record even if the logger allowed it.',exercise='Create an isolated warning logger and verify that an info event is excluded.',solution='Set the logger threshold, disable propagation and clean up the handler after the assertion.',solution_code='''import io, logging
s = io.StringIO(); log = logging.getLogger("lesson.warning")
log.handlers.clear(); log.propagate = False; log.setLevel(logging.WARNING)
h = logging.StreamHandler(s); log.addHandler(h)
log.info("skip"); log.warning("check schema")
assert s.getvalue().strip() == "check schema"
log.removeHandler(h); h.close()''',quiz='Where should a reusable library normally configure application-wide handlers? A: on every import; B: in the calling applicationâ€™s configuration.',explanation='Library-level global configuration can override the host application and duplicate records.',mistakes='Do not attach a new handler on every call. Avoid logging secret data, swallowing exceptions after logging, or asserting exact traceback paths across machines.',application='Record row counts, schema validation failures and experiment identifiers without exposing dataset contents.',limits='Logging can block or consume storage. A log line does not guarantee durable delivery, and operational traces do not replace tests.',compare='print is suitable for an intentional CLI result. Logging is appropriate for configurable diagnostics; metrics summarize repeated events numerically.',reference=[('Python logging HOWTO','https://docs.python.org/3.12/howto/logging.html')])

add('debugging',intro='Debugging is the process of turning an observed failure into a small explanation and a regression check. Start from reproducible evidence rather than changing many lines until the output looks right.',intuition='Treat a bug as a disagreement between a predicted state and an observed state; locate the earliest disagreement.',theory='Read a traceback from its final exception message back through the relevant frames. Distinguish the line where failure surfaced from the earlier line that created an invalid value. Reduce input while preserving the failure. Inspect types, lengths, keys and units before inspecting every row. A breakpoint pauses execution so you can examine locals, step into a call, step over it or continue; do not leave an interactive breakpoint in unattended jobs. Use repr to reveal hidden whitespace and exception chaining to preserve the original cause when adding context. Avoid broad except blocks that transform every failure into a plausible default. After finding the cause, write a failing assertion for the minimal case and confirm that the repair fixes that case without changing the intended behavior on ordinary inputs. Debugging tools observe execution; they cannot decide the intended specification for you.',code='''def buggy_mean(values): return sum(values)//len(values)
assert buggy_mean([1, 2]) == 1  # reproduces unintended truncation
def mean(values):
    if not values: raise ValueError("empty sequence")
    return sum(values)/len(values)
assert mean([1, 2]) == 1.5
assert mean([2, 4]) == 3
try: mean([])
except ValueError as error: assert str(error) == "empty sequence"''',library='''import traceback
def parse_count(text):
    try: return int(text)
    except ValueError as error:
        raise ValueError("count must be an integer") from error
try: parse_count("two")
except ValueError as error:
    report = "".join(traceback.format_exception(error))
    assert "count must be an integer" in report
    assert isinstance(error.__cause__, ValueError)''',result='The minimal [1, 2] case exposes floor-division truncation; the repaired mean is 1.5. The chained error retains the original conversion failure.',reasoning='The sum is 3 and count 2. True division yields 1.5; floor division yields 1, an error of -0.5. An all-even input can hide this bug.',exercise='Find and repair an off-by-one moving window that omits the final valid window.',solution='There are n-width+1 windows for a positive width no larger than n; reject invalid widths.',solution_code='''def windows(values, width):
    if not 1 <= width <= len(values): raise ValueError("invalid width")
    return [values[i:i+width] for i in range(len(values)-width+1)]
assert windows([1, 2, 3], 2) == [[1, 2], [2, 3]]
assert windows([1], 1) == [[1]]''',quiz='After repairing a bug, what best protects against its return? A: delete the failing input; B: keep a regression test for it.',explanation='A retained minimal failing case documents the specification and catches the same behavior later.',mistakes='Do not change data and code simultaneously during diagnosis. Avoid printing confidential rows. A passing ordinary case does not establish correctness at boundaries.',application='Diagnose incorrect feature summaries using minimal input fixtures and explicit numerical expectations.',limits='An interactive debugger requires a running process and can alter timing. Race conditions and production-only environments may need additional instrumentation.',compare='Logging observes a running pipeline over time; a debugger inspects a paused state; tests preserve expected behavior after a fix.',reference=[('Python debugger','https://docs.python.org/3.12/library/pdb.html')])

add('unit-testing',intro='Unit tests check a small behavioral contract independently of a full notebook or application. Good tests fail for plausible incorrect implementations, not only for syntax mistakes.',intuition='A test is an executable example with an independent expected answer and a clear reason for failure.',theory='Arrange a small input, act by calling the function, then assert observable behavior. Test ordinary cases, boundaries and invalid input separately so failures explain the broken promise. Derive expected results manually rather than calling the same implementation twice. For floating-point results use a justified tolerance; too-wide tolerances hide numerical errors. Keep tests deterministic by controlling randomness, time and external files. unittest provides TestCase assertions, setup/teardown and a runner in the standard library; pytest offers a different fixture and assertion style. Use temporary directories for filesystem tests and avoid calling real paid or remote services in unit tests. Mock only the external boundary whose behavior is irrelevant to the current contract, and do not mistake a mocked response for proof of provider correctness. A high coverage percentage records execution, not the quality of the assertions.',code='''def median3(values):
    if len(values) != 3: raise ValueError("exactly three values required")
    return sorted(values)[1]
assert median3([9, 1, 4]) == 4
assert median3([2, 2, 8]) == 2
try: median3([])
except ValueError: pass
else: raise AssertionError("missing length check")''',library='''import unittest, io
def divide(a, b):
    if b == 0: raise ValueError("zero denominator")
    return a/b
class DivisionTests(unittest.TestCase):
    def test_result(self): self.assertAlmostEqual(divide(1, 3), 1/3)
    def test_zero(self):
        with self.assertRaisesRegex(ValueError, "zero denominator"): divide(1, 0)
result = unittest.TextTestRunner(stream=io.StringIO()).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(DivisionTests))
assert result.wasSuccessful() and result.testsRun == 2''',result='The median checks handle unsorted values and ties. The standard-library runner executes two tests with no failures and captures its report in memory.',reasoning='Sorting [9,1,4] yields [1,4,9], so the middle value is 4. The mean is 14/3, which is different and would fail the median contract.',exercise='Test a normalizer that trims and lowercases labels, including an all-whitespace boundary.',solution='Use independently specified expected strings and keep input/output examples explicit.',solution_code='''def normalize(label): return label.strip().lower()
cases = [("  HIGH ", "high"), ("", ""), ("  ", "")]
for value, expected in cases: assert normalize(value) == expected
assert normalize(normalize(" HIGH ")) == normalize(" HIGH ")''',quiz='Which expected result is more independent? A: calling the function a second time; B: a manually derived value for a tiny fixture.',explanation='Duplicating the implementationâ€™s calculation can reproduce its error in the test oracle.',mistakes='Do not assert only that a function returns something. Avoid tests depending on execution order, mutable shared fixtures or exact elapsed times.',application='Protect feature transformations and schema validators with deterministic examples before assembling a training pipeline.',limits='Unit tests cannot certify end-to-end data quality, deployment configuration or every possible input. Assertions can be disabled in optimized Python, so validation runs must not use -O.',compare='Unit tests isolate contracts; integration tests exercise collaboration; exploratory analysis discovers questions. Each addresses different evidence.',reference=[('Python unittest','https://docs.python.org/3.12/library/unittest.html')])

add('advanced-python-descriptors-and-concurrency',intro='Descriptors control attribute access; concurrency coordinates overlapping work. Learn both mechanisms through small independent examples, and distinguish scheduling from guaranteed speedup.',intuition='A descriptor acts as a reusable attribute rule. A task executor is a manager that schedules independent calls and returns their eventual results.',theory='An object implementing __get__ participates in descriptor lookup. A data descriptor also implements __set__ or __delete__ and takes precedence over a same-named instance dictionary entry. Properties are a familiar descriptor use. __set_name__ can record the attribute name when the owner class is created, allowing one reusable validator to store values under per-attribute names. Descriptors should handle class access, where instance is None. For concurrency, ThreadPoolExecutor schedules callables on threads. Threads can overlap waiting, but pure Python CPU loops in conventional CPython 3.12 do not generally gain parallel bytecode execution because of the GIL. Process-based executors can parallelize CPU work but require serializable arguments/results and an import-safe entry point. Shared mutable state still needs synchronization. executor.map returns results in input order; that does not prove completion order. Bound task submission and clean up the executor with a context manager. Asyncio is cooperative I/O scheduling, not a replacement for CPU parallelism.',code='''class Positive:
    def __set_name__(self, owner, name): self.storage = "_" + name
    def __get__(self, instance, owner):
        if instance is None: return self
        return getattr(instance, self.storage)
    def __set__(self, instance, value):
        if value <= 0: raise ValueError("positive value required")
        setattr(instance, self.storage, value)
class Config:
    batch_size = Positive()
c = Config(); c.batch_size = 8
assert c.batch_size == 8 and isinstance(Config.batch_size, Positive)
try: c.batch_size = 0
except ValueError: pass
assert c.batch_size == 8''',library='''from concurrent.futures import ThreadPoolExecutor
def square(value): return value*value
with ThreadPoolExecutor(max_workers=2) as executor:
    values = list(executor.map(square, [3, 1, 2]))
assert values == [9, 1, 4]''',result='The descriptor rejects zero and preserves batch size 8. The executor returns [9,1,4] in input order; this example deliberately makes no speed claim.',reasoning='With tasks taking 2, 2 and 2 time units, a perfectly balanced two-worker schedule has an idealized lower bound of at least 4 units for indivisible tasks, before overhead. Three tasks are not six units of guaranteed real elapsed time.',exercise='Propagate an executor task failure rather than silently replacing it with zero.',solution='Call future.result and handle the specific exception at the caller boundary.',solution_code='''from concurrent.futures import ThreadPoolExecutor
def inverse(value): return 1/value
with ThreadPoolExecutor(max_workers=1) as executor:
    future = executor.submit(inverse, 0)
    try: future.result()
    except ZeroDivisionError: pass
    else: raise AssertionError("task failure hidden")''',quiz='Does executor.map returning input-ordered results establish that tasks completed in that order? A: yes; B: no.',explanation='Result presentation and completion scheduling are separate properties.',mistakes='Do not use threads as an automatic CPU speedup. Avoid unbounded task lists, descriptors storing all instancesâ€™ data on themselves, and process executors launched from import side effects.',application='Reuse configuration validation and coordinate independent I/O-oriented preprocessing tasks with explicit failure handling.',limits='The examples run trusted local functions, not untrusted code. Processes add serialization and startup costs. Interpreter builds differ; do not extrapolate CPython 3.12 GIL behavior to every Python implementation.',compare='Use a property for one attribute, a descriptor for reusable access rules, threads for suitable waiting-heavy work and processes for appropriately sized CPU tasks.',reference=[('Descriptor HOWTO','https://docs.python.org/3.12/howto/descriptor.html'),('concurrent.futures','https://docs.python.org/3.12/library/concurrent.futures.html')])

if __name__=='__main__':write(units)
