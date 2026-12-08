# Python built-in functions: working reference

These are Python 3 built-ins, available without import. Signatures below show common forms, not every overload. Run examples in a fresh interpreter. The [official reference](https://docs.python.org/3/library/functions.html) is authoritative for complete signatures and version changes.

| Function / syntax | Parameters and returned value | Example → result | ML use / common error |
|---|---|---|---|
| `print(*objects, sep=' ', end='\n')` | Objects to display; returns `None` | `print(2, 3)` writes `2 3` | Inspect intermediate values; do not use its return as a prediction. |
| `input(prompt='')` | Prompt; returns text read from stdin | user types 12 → `'12'` | Validate before conversion; never pass to `eval`. |
| `len(obj)` | Sized object; integer length | `len([4, 5])` → `2` | Row counts; a generator usually has no length. |
| `type(obj)` | Object; returns its class | `type(3).__name__` → `'int'` | Inspect schema; prefer `isinstance` when subclasses should count. |
| `isinstance(obj, classinfo)` | Type or tuple of types; bool | `isinstance(3, (int, float))` → `True` | Validation; bool is an int subclass. |
| `int(x, base=10)` | Numeric input, or text with optional base; integer | `int('11', 2)` → `3` | Count parsing; `int('1.2')` fails. |
| `float(x)` | Number or numeric text; float | `float('1.5')` → `1.5` | Measurements; also accepts `nan`, so check finiteness. |
| `bool(x=False)` | Object; truth value | `bool('False')` → `True` | Nonempty text is true; parse Boolean strings explicitly. |
| `str(obj='')` | Object; display text | `str(12)` → `'12'` | Report formatting; not a serialization format. |
| `repr(obj)` | Object; diagnostic representation | `repr('a\n')` displays quotes/escape | Detect whitespace. |
| `list(iterable=())` | Iterable; mutable list | `list(range(3))` → `[0,1,2]` | Materialize a small batch; avoid unbounded streams. |
| `tuple(iterable=())` | Iterable; tuple | `tuple([2,3])` → `(2,3)` | Shapes; nested mutables are still mutable. |
| `set(iterable=())` | Hashable items; unique set | `set([1,1,2])` → `{1,2}` | Distinct entities; loses counts and order. |
| `frozenset(iterable=())` | Hashable items; immutable set | `len(frozenset([1,1]))` → `1` | Immutable membership keys. |
| `dict(mapping_or_pairs=(), **kwargs)` | Key/value pairs; dictionary | `dict([('x',2)])` → `{'x':2}` | Feature metadata; duplicate keys overwrite. |
| `range(start=0, stop, step=1)` | Integer boundaries; range object | `list(range(1,5,2))` → `[1,3]` | Batch indices; stop excluded, step cannot be zero. |
| `enumerate(iterable, start=0)` | Iterable/index origin; iterator of pairs | `list(enumerate(['a']))` → `[(0,'a')]` | Row diagnostics; not an array index validator. |
| `zip(*iterables, strict=False)` | Iterables; iterator of tuples | `list(zip([1],[2]))` → `[(1,2)]` | Pair targets/predictions; use strict=True to reject unequal lengths. |
| `sum(iterable, start=0)` | Numeric items; accumulated total | `sum([2,4])` → `6` | Aggregation; use `math.fsum` for improved float summation accuracy. |
| `min(iterable, default=...)` | Comparable items; minimum | `min([3,1])` → `1` | Bounds; empty input without default fails. |
| `max(iterable, key=None)` | Items and optional comparison key; winning item | `max(['a','bbb'], key=len)` → `'bbb'` | Select run; define tie behavior. |
| `sorted(iterable, key=None, reverse=False)` | Iterable; new sorted list | `sorted([3,1])` → `[1,3]` | Rank results; `list.sort()` mutates and returns None. |
| `reversed(sequence)` | Reversible object; reverse iterator | `list(reversed([1,2]))` → `[2,1]` | Reverse traversal; not arbitrary generators. |
| `abs(x)` | Number; magnitude | `abs(-3)` → `3` | Absolute error. |
| `round(number, ndigits=None)` | Precision; rounded number | `round(2.5)` → `2` | Ties to even; not exact decimal accounting. |
| `pow(base, exp, mod=None)` | Exponent, optional integer modulus; power | `pow(2,3)` → `8` | Polynomial features; beware overflow in fixed-width libraries. |
| `divmod(a,b)` | Dividend/divisor; quotient/remainder tuple | `divmod(7,2)` → `(3,1)` | Batch planning; divisor cannot be zero. |
| `all(iterable)` | Truth values; bool | `all([])` → `True` | Validation; empty datasets may need an additional check. |
| `any(iterable)` | Truth values; bool | `any([0,2])` → `True` | Detect failures; short-circuits. |
| `iter(obj)` | Iterable; iterator | `next(iter([4,5]))` → `4` | Streaming; iterable and iterator are different interfaces. |
| `next(iterator, default=...)` | Iterator; next value/default | `next(iter([]), None)` → `None` | Consume streams; without default exhaustion raises StopIteration. |
| `map(function, *iterables)` | Callable/input streams; lazy iterator | `list(map(int,['1','2']))` → `[1,2]` | Parsing; exceptions occur when consumed. |
| `filter(function, iterable)` | Predicate/items; lazy iterator | `list(filter(None,[0,1]))` → `[1]` | Filtering; this drops zero. |
| `open(file, mode='r', encoding=None)` | Path/mode/encoding; file object | `with open(path, encoding='utf-8') as f:` | Use a context manager; errors include missing files and invalid encoding. |
| `getattr(obj, name, default=...)` | Attribute name; attribute/default | `getattr('x','upper')()` → `'X'` | Interface inspection; avoid untrusted dynamic dispatch. |
| `hasattr(obj, name)` | Object/name; bool | `hasattr([], 'append')` → `True` | Capability inspection; properties can execute code. |
| `callable(obj)` | Object; bool | `callable(len)` → `True` | Callback checks; does not verify a signature. |
| `id(obj)` | Object; identity integer | `a=[]; id(a)==id(a)` → `True` | Explain aliasing; not a persistent identifier. |
| `hash(obj)` | Hashable object; hash integer | `hash((1,2)) == hash((1,2))` → `True` | Dictionary mechanics; not a stable cross-process content digest. |
| `help(obj)` | Object/name; help display, returns None | `help(len)` prints documentation | Explore signatures interactively. |

`eval`, `exec` and `compile` also exist. They are not appropriate parsers for untrusted data. `globals`, `locals`, `vars`, `dir`, `super`, `property`, `staticmethod` and `classmethod` belong in the planned advanced Python/object-model lessons. `bin`, `oct`, `hex`, `ord`, `chr`, `format`, `bytes`, `bytearray`, `memoryview`, `complex`, `slice`, `object`, `issubclass`, `delattr`, `setattr`, `ascii`, `aiter`, `anext`, `breakpoint` and `__import__` are listed here for discoverability; consult their official documentation before use. This is a common-built-ins reference, not an assertion of full advanced coverage.

Practice: predict `all([])`, explain `zip` truncation, and replace a loop that constructs squared values with a comprehension. Answers: True by the identity for conjunction; zip stops at the shortest input unless strict checking is requested; `[x*x for x in values]` constructs a list eagerly.
