"""Reviewed first-fortnight lesson sources. Run after build_catalog.py."""
import json
import re
from pathlib import Path
from build_catalog import ROOT, build

# Each entry supplies concept-specific teaching, a deterministic runnable example,
# two worked assessment items and an independent extension exercise.
LESSONS = [
dict(slug='python-introduction', goal='Trace a short Python program and distinguish source code, interpreter and output.',
why='An ML experiment is a sequence of explicit transformations. Python lets you express those transformations and inspect intermediate results.',
intuition='A recipe is text until a cook follows it. A .py file is source text; the interpreter executes its statements. A notebook adds saved cells and output, but its kernel still runs Python.',
theory='Statements normally run from top to bottom. A comment begins with # outside a string. Calling print(value) writes a textual representation and a newline to standard output; its return value is None. Expressions compute values; statements organize execution. Indentation forms blocks rather than merely decorating text.',
code='samples = 12\nfeatures = 3\nprint("cells:", samples * features)\nprint(type(samples).__name__)', output='cells: 36\nint\n',
interpret='The first line reports 36 feature cells, not 36 samples. The second reports the type of the object bound to samples.',
mistake='Typing Python into a PowerShell prompt does not start a Python interpreter. Save a .py file and invoke python filename.py. In a notebook, rerun from a fresh kernel before trusting saved output.',
compare='A script favors reproducible ordered execution; a notebook favors exploration but permits hidden execution order. Use both deliberately.',
exercise='Add a fourth feature and print the new cell count without writing the answer as a literal.', solution='Set features = 4; samples * features is 48.',
question='What does print(print(3)) output?', answer='3 followed by None on the next line.', explanation='The inner print writes 3 and returns None; the outer print displays that returned value.',
mini='Write a dataset-card script that prints a dataset name, row count and feature count.', math='For 12 rows and 3 features, how many feature values exist?', math_answer='12 × 3 = 36; target values, if stored separately, are not included.',
interview='Why can a notebook appear correct and fail after restarting its kernel?', visual='source text → interpreter → values and side effects → printed output'),
dict(slug='installation-and-environment-setup', goal='Create an isolated Python environment and verify which interpreter runs a script.',
why='Two projects may require incompatible package versions. A project environment keeps their installed dependencies separate.',
intuition='The interpreter is the engine; an environment is a project-specific engine location plus its packages. An editor selects an engine but is not itself Python.',
theory='Install a supported Python 3 release from python.org. On Windows verify py --version; on macOS/Linux verify python3 --version. From a project folder run py -m venv .venv on Windows or python3 -m venv .venv elsewhere. Run .venv/Scripts/python.exe -m pip --version on Windows or .venv/bin/python -m pip --version on POSIX. Direct interpreter paths avoid shell activation restrictions. In VS Code select this interpreter. For Jupyter install ipykernel in that environment and select its kernel. Colab offers a temporary hosted runtime; save notebooks and data separately.',
code='import sys\nfrom pathlib import Path\nprint(sys.version_info.major)\nprint(Path(sys.executable).is_file())', output='3\nTrue\n',
interpret='3 verifies the language major version; True verifies that this running interpreter has an executable file. Inspect sys.executable locally to confirm the selected environment.',
mistake='A plain pip command may target a different Python installation. Use the selected interpreter with -m pip. Do not commit .venv, credentials or private datasets.',
compare='venv isolates Python packages, not the operating system. Containers also package system dependencies; neither automatically makes arbitrary untrusted code safe.',
exercise='Print sys.executable locally and compare it with the interpreter selected in VS Code.', solution='The paths should identify the same environment. If they differ, change the selected interpreter or notebook kernel and rerun.',
question='Why can pip report installed while import fails?', answer='pip may have installed into a different interpreter environment.', explanation='Package resolution uses the running interpreter’s search path; another environment’s packages are not automatically shared.',
mini='Create a clean project directory, environment, hello.py and installation log. Record the exact interpreter and package versions.', math='Does installing a package into two environments double the number of Python language versions?', math_answer='No. Environment count and interpreter version count are different concepts; no numerical derivation is relevant.',
interview='How would you diagnose a notebook using the wrong interpreter?', visual='project A → .venv A → packages A; project B → .venv B → packages B'),
dict(slug='variables', goal='Predict assignment, rebinding and aliasing without assuming variables are boxes that copy objects.',
why='Features, model parameters and configuration need meaningful names. Understanding references prevents accidental shared mutation.',
intuition='A name is a label attached to an object. Assigning a second label does not necessarily create a second object. In the example, [1, 2] constructs a mutable list (an ordered collection), and append adds an item to that list. This is a preview; the lists lesson explains its full interface.',
theory='name = expression evaluates the right side and binds a name. Python names are dynamically bound; the objects have types. Reassignment changes a binding. Mutating a list changes that object, visible through all aliases. Use descriptive snake_case names and avoid replacing built-in names such as list or sum.',
code='count = 3\nbackup = count\ncount = 4\nprint(count, backup)\nvalues = [1, 2]\nalias = values\nalias.append(3)\nprint(values)', output='4 3\n[1, 2, 3]\n',
interpret='Rebinding count does not alter backup. append mutates the shared list, so values sees the new element.',
mistake='Use == to compare and = to assign. Reading a local name before assigning it can raise UnboundLocalError. A shallow list copy still shares nested mutable objects.',
compare='b = a shares an object; b = a.copy() creates a new outer list. Immutable numbers cannot be changed in place.',
exercise='Make alias an independent outer list so appending 3 leaves values equal to [1, 2].', solution='Replace alias = values with alias = values.copy().',
question='After a = [0]; b = a; a = [1], what is b?', answer='[0]', explanation='Rebinding a does not mutate the old list, which is still referenced by b.',
mini='Represent training and evaluation configuration separately; demonstrate that updating one does not change the other.', math='If n = 5, m = n, n = n + 2, what is m?', math_answer='5. The expression creates the value 7 and rebinds n; m still refers to 5.',
interview='What is the difference between rebinding and mutation?', visual='before: a,b → list 1; after rebinding: a → list 2, b → list 1'),
dict(slug='data-types-and-type-conversion', goal='Choose core scalar types and convert textual data with explicit failure handling.',
why='CSV fields and user input arrive as strings. Numeric algorithms require valid numbers, and missingness requires a deliberate representation.',
intuition='"12" is a sequence of two characters; 12 is an integer. They look similar when printed but permit different operations.',
theory='int represents arbitrary-size integers subject to available memory. float is finite-precision binary floating point. bool has True and False; None represents absence. str is immutable Unicode text. int(text) parses integer syntax and raises ValueError on invalid input; float(text) parses floating-point syntax. str(value) returns text. bool(value) tests truthiness, not the meaning of an English word. int(3.9) truncates toward zero.',
code='raw = "12"\nvalue = int(raw)\nprint(value + 3)\nprint(bool("False"), bool(""))\nprint(round(0.1 + 0.2, 2))\nprint(None is None)', output='15\nTrue False\n0.3\nTrue\n',
interpret='A nonempty string is truthy even when its characters spell False. Rounded display does not make binary floating-point arithmetic exact.',
mistake='int("3.5") raises ValueError. bool("0") is True. Use is None for an absence check; do not treat every zero as missing.',
compare='Integers suit counts; floats suit approximate measurements; decimal.Decimal is useful when exact decimal arithmetic is required. None and zero express different facts.',
exercise='Convert the strings "2", "4", "6" to integers and compute their mean.', solution='values = [int(x) for x in ["2", "4", "6"]]; sum(values) / len(values) returns 4.0.',
question='Why is 0.1 + 0.2 == 0.3 generally False?', answer='The binary floating-point representations are rounded.', explanation='Most decimal fractions have no finite binary representation. Compare computed measurements with a justified tolerance, for example math.isclose.',
mini='Build a parser that distinguishes an empty measurement from a valid zero; reject malformed input with a useful message.', math='What does int(-3.9) return?', math_answer='-3: truncation toward zero differs from floor, which would be -4.',
interview='Why can silently converting a missing value to zero damage a model?', visual='CSV text → validation → numeric value or explicit missing value'),
dict(slug='operators', goal='Predict arithmetic, comparisons, Boolean logic and precedence in feature formulas.',
why='Feature engineering uses arithmetic, while data checks combine comparisons. A precedence error can silently select the wrong data.',
intuition='Operators are compact functions with rules about operand types and grouping. Parentheses communicate your intended order.',
theory='+, -, *, / perform arithmetic; / returns floating-point division for integers. // computes floor division, % the corresponding remainder, and ** exponentiation. Comparisons return booleans; chained comparisons such as 0 <= x < 1 are supported. and and or short-circuit and return an operand, not necessarily bool. not negates truthiness. in tests membership; == tests equality; is tests identity.',
code='print(7 / 2, 7 // 2, 7 % 2)\nprint(-7 // 2, -7 % 2)\nprint(2 + 3 * 4, (2 + 3) * 4)\nprint(0 <= 0.7 < 1)\nprint("" or "unknown")', output='3.5 3 1\n-4 1\n14 20\nTrue\nunknown\n',
interpret='For -7 and divisor 2, quotient -4 and remainder 1 satisfy -7 = 2 × (-4) + 1. The fallback expression returns a string.',
mistake='^ is bitwise XOR, not exponentiation. Comparing floats for exact equality can be fragile. is should not replace == for numeric or textual comparisons.',
compare='Python and/or operate on truthiness of single objects. NumPy arrays use elementwise & and | with parentheses; that comes later.',
exercise='Compute how many full batches and remaining rows exist for 103 rows with batch size 16.', solution='103 // 16 = 6 full batches and 103 % 16 = 7 remaining rows.',
question='What is -2 ** 2, and how do you square negative two?', answer='-4; use (-2) ** 2 to get 4.', explanation='Exponentiation binds more tightly than unary negation on its left.',
mini='Write a batch planner that prints full batches, leftovers and total batches including a partial batch.', math='Derive the total batch count for positive n and b.', math_answer='q = n // b and r = n % b. Total batches are q + (1 if r else 0); equivalently (n + b - 1) // b.',
interview='How can short-circuit evaluation prevent division by zero?', visual='103 rows → 6 full groups of 16 + 7 remaining'),
dict(slug='conditions', goal='Write mutually exclusive branches and test boundary cases for a decision rule.',
why='Input validation and model thresholds turn numeric values into actions. Boundary choices change how many cases are accepted.',
intuition='A decision tree in code asks questions in order and follows the first true branch.',
theory='if condition: starts a block. elif adds another test only when earlier tests failed; else handles all remaining cases. Four spaces are the conventional indentation. Truthiness treats zero, empty collections, None and False as false. Prefer explicit comparisons when zero is a meaningful observation. Validate preconditions before applying a business rule.',
code='score = 0.7\nif not 0 <= score <= 1:\n    decision = "invalid"\nelif score >= 0.7:\n    decision = "review"\nelif score >= 0.3:\n    decision = "watch"\nelse:\n    decision = "pass"\nprint(decision)', output='review\n',
interpret='The score 0.7 belongs to review because the comparison includes equality. Change score to 0.2, 0.3 and 1.1 and rerun: expected decisions are pass, watch and invalid. These are illustrative policy outputs, not calibrated risk predictions.',
mistake='Independent if blocks can all run; an if/elif chain selects one branch. IndentationErrors prevent execution. A NaN requires an explicit policy in production.',
compare='Use a dictionary for exact category lookup; use branches for ranges and overlapping predicates with intentional priority.',
exercise='Add tests for scores 0, 0.299, 0.3, 0.699, 0.7 and 1.', solution='Expected results are pass, pass, watch, watch, review, review. Test just below, exactly at and just above each threshold.',
question='Why can if score: be wrong when validating a probability?', answer='A valid score of 0 is falsey.', explanation='Truthiness does not enforce the required range or distinguish valid zero from missingness.',
mini='Implement a rule that routes invalid measurements for correction and valid measurements into low/medium/high bands.', math='If the review threshold changes from 0.7 to 0.6, can the review count decrease on fixed valid scores?', math_answer='No. Every score at least 0.7 is also at least 0.6; the selected set can only grow or stay unchanged.',
interview='How would you test a decision boundary?', visual='[0,0.3) pass | [0.3,0.7) watch | [0.7,1] review'),
dict(slug='loops', goal='Use for and while safely to aggregate measurements and stop iterative work.',
why='Data cleaning and optimization repeatedly apply operations. You need control over iteration and termination before studying vectorization.',
intuition='A for loop visits items in an iterable. The example uses [2, 4, 6], a list literal containing three values in order; the collections lessons explain its full interface later. A while loop repeats while its condition stays true; you must make progress toward stopping.',
theory='for name in iterable binds one item at a time. range(start, stop, step) describes integers excluding stop and returns a compact range object. break exits the nearest loop; continue skips to its next iteration. enumerate(iterable, start=0) yields index/value pairs. Avoid modifying the collection you are iterating. Accumulators usually start at an identity: 0 for addition and 1 for multiplication.',
code='total = 0\nfor index, value in enumerate([2, 4, 6]):\n    total += value\nprint(total, index)\nsteps = 0\nerror = 8\nwhile error > 1:\n    error /= 2\n    steps += 1\nprint(steps, error)', output='12 2\n3 1.0\n',
interpret='The last index is 2 because indexing begins at zero. The while loop halves 8 three times, reaching its stopping boundary.',
mistake='range(3) yields 0, 1, 2. A while loop whose condition never changes can run forever. A break exits only the innermost loop.',
compare='sum is clearer for a simple sum. A loop is better when each step has distinct control flow. Vectorization is effective for large homogeneous numeric operations.',
exercise='Compute the sum of squared values in [1, 2, 3] using an explicit loop.', solution='Start total = 0; for each x add x * x; the result is 14.',
question='How many values does range(2, 9, 3) generate?', answer='Three: 2, 5, 8.', explanation='Start at 2 and add 3 until the next value would reach or exceed the exclusive stop 9.',
mini='Scan sensor readings, skip None values and count usable readings before computing their mean.', math='For n records and one constant-cost operation per record, how does work scale?', math_answer='Linearly, O(n). Two nested loops each visiting n items perform n² iterations, O(n²).',
interview='When is a while loop more appropriate than a for loop?', visual='initialize → test → process → update → test → stop'),
dict(slug='strings', goal='Clean and format text while respecting immutability and exact matching.',
why='Column names, identifiers, file paths and NLP input are text. Accidental whitespace creates apparently different categories.',
intuition='A string is an ordered immutable sequence of Unicode code points. Text methods return new strings rather than modifying the old one.',
theory='s[index] retrieves a one-character string; s[start:stop:step] slices with an exclusive stop. strip() removes leading/trailing whitespace by default, not interior spaces. lower() normalizes case for simple tasks; casefold() supports stronger caseless matching. split(sep) returns a list; sep.join(strings) returns one string. f"{value:.2f}" formats a numeric value to two decimal places for display.',
code='raw = "  Model A  "\nclean = raw.strip().lower()\nprint(repr(clean))\nprint(clean[:5])\nprint("|".join(["train", "test"]))\nprint(f"accuracy={0.875:.2f}")', output="'model a'\nmodel\ntrain|test\naccuracy=0.88\n",
interpret='The internal space survives. Formatting rounds the displayed number; it does not change the stored value.',
mistake='strip("ab") removes any a or b characters at the ends, not an exact substring. Use removeprefix/removesuffix for exact affixes. Do not split arbitrary CSV text with split(","); quoted fields need csv.',
compare='A list of characters is mutable; a str is not. bytes represent encoded data and require an explicit encoding such as UTF-8 for decoding.',
exercise='Normalize "  HIGH_risk  " to "high-risk" with strip, lower and replace.', solution='text.strip().lower().replace("_", "-") returns "high-risk".',
question='What does "abc"[1:3] return?', answer='"bc"', explanation='Positions 1 and 2 are included; the stop index 3 is excluded.',
mini='Normalize column labels and report collisions, such as "Age" and " age " mapping to the same cleaned label.', math='How many adjacent character bigrams exist in a string of length n ≥ 1?', math_answer='n - 1. A two-character window may start at indices 0 through n - 2.',
interview='Why should a text-cleaning pipeline preserve the original text?', visual='raw text → trim → case policy → normalized text + audit trail'),
dict(slug='lists', goal='Index, slice, mutate and copy ordered collections deliberately.',
why='Small batches of records and experiment results naturally form ordered Python collections.',
intuition='A list holds references in order. It can grow and shrink, and its elements do not need to share one type.',
theory='[a, b] constructs a list. append(value) adds one item and returns None; extend(iterable) adds each supplied item. pop(index=-1) removes and returns an item. Indexing outside bounds raises IndexError; slices clip gracefully. sorted(items, key=None, reverse=False) returns a new list; items.sort() changes the original and returns None. Slicing makes a shallow copy.',
code='scores = [3, 1, 2]\nscores.append(4)\nprint(scores[-1], scores[1:3])\nordered = sorted(scores)\nprint(ordered)\nprint(scores)\nprint(scores.append(5))', output='4 [1, 2]\n[1, 2, 3, 4]\n[3, 1, 2, 4]\nNone\n',
interpret='sorted leaves scores in insertion order. append returns None despite changing scores.',
mistake='rows = [[0] * 2] * 3 repeats references to the same inner list. Use [[0] * 2 for _ in range(3)] for independent rows. Do not assign the return value of sort as if it were the sorted list.',
compare='Lists preserve order and support mutation; tuples are immutable sequences. A numeric NumPy array typically stores a homogeneous typed buffer and supports elementwise arithmetic; list + concatenates.',
exercise='Create independent rows of zeros, change row 0 column 0 to 9 and verify row 1 remains unchanged.', solution='rows = [[0, 0] for _ in range(3)]; rows[0][0] = 9; rows[1] remains [0, 0].',
question='What is [1, 2] * 2?', answer='[1, 2, 1, 2]', explanation='Sequence multiplication repeats elements; it is not elementwise numeric scaling.',
mini='Maintain experiment records in a list, sort a copied view by validation score and preserve original run order.', math='What is the middle index of a nonempty odd-length list of size n?', math_answer='n // 2; for n = 5 this is index 2, the third item.',
interview='What does a shallow copy fail to isolate?', visual='list slots → object references; nested list slots may share inner objects'),
dict(slug='tuples', goal='Use immutable sequences for fixed records and understand conditional hashability.',
why='Coordinates, shapes and compound keys benefit from fixed structure. They should not change length accidentally.',
intuition='A tuple freezes the sequence of references, not every object those references point to.',
theory='Commas create a tuple: (3,) contains one item while (3) is just an integer expression. Indexing and slicing follow sequence rules. a, b = pair unpacks exactly two elements; head, *tail = values collects the rest into a list. A tuple is hashable only if all its elements are hashable. A tuple containing a list cannot be a dictionary key.',
code='shape = (3, 2)\nrows, columns = shape\nprint(rows * columns)\nrecord = ("run-1", [0.8])\nrecord[1].append(0.9)\nprint(record)\nprint(type((3,)).__name__)', output="6\n('run-1', [0.8, 0.9])\ntuple\n",
interpret='The tuple still has the same two references; the referenced list changed internally.',
mistake='Tuple item assignment raises TypeError. Forgetting the comma in a one-item tuple silently creates a different type. Unpacking the wrong number of items raises ValueError.',
compare='Use a tuple for a fixed positional record, a list for changing-length collections, and a dataclass for records whose named fields improve readability.',
exercise='Unpack (32, 8) into batch_size and features and compute the number of cells.', solution='batch_size, features = (32, 8); batch_size * features gives 256.',
question='Can ([1], 2) be used as a dictionary key?', answer='No.', explanation='The inner list is unhashable, so the containing tuple is unhashable too.',
mini='Store a model input shape as a tuple and validate that incoming rows have the expected feature count.', math='A shape (4, 3, 2) represents how many scalar cells?', math_answer='4 × 3 × 2 = 24; the dimensions describe counts along three axes.',
interview='Does tuple immutability guarantee a deeply immutable record?', visual='tuple → fixed references → possibly mutable objects'),
dict(slug='sets', goal='Deduplicate and compare collections when order and repetition are irrelevant.',
why='Train/test entity overlap is a leakage risk. Set intersection finds shared IDs directly.',
intuition='A set answers which distinct values are present, not how often or in which order.',
theory='set(iterable) removes duplicate equal values; {} creates a dictionary, so an empty set is set(). Elements must be hashable. add(value) mutates and returns None. discard(value) tolerates absence; remove(value) raises KeyError if missing. | is union, & intersection, - difference and ^ symmetric difference. Membership is average O(1) for typical hashing, not a worst-case guarantee.',
code='train = {1, 2, 3}\ntest = {3, 4}\nprint(sorted(train & test))\nprint(sorted(train | test))\nprint(sorted(train - test))\nprint(len(set([1, 1, 2])))', output='[3]\n[1, 2, 3, 4]\n[1, 2]\n2\n',
interpret='Entity 3 occurs in both sets. Sorting is only for stable display; it produces a list.',
mistake='A set is not indexable and does not promise a useful presentation order. Converting to a set loses frequency information. Mutable lists cannot be members.',
compare='A dictionary maps keys to values; a set stores only members. collections.Counter preserves counts that a set discards.',
exercise='Find IDs present in expected = {1,2,3,4} but missing from observed = {2,4}.', solution='expected - observed is {1,3}; sort the result if stable output is needed.',
question='What does len({True, 1, 1.0}) return?', answer='1', explanation='These values compare equal and have compatible hashes, so they occupy one membership slot.',
mini='Write a split audit that reports shared customer IDs between training and testing files and fails if overlap is forbidden.', math='If |A|=3, |B|=2 and |A∩B|=1, what is |A∪B|?', math_answer='3 + 2 - 1 = 4; the intersection was counted twice and must be subtracted once.',
interview='When is deduplication harmful?', visual='train {1,2,[3]} ∩ test {[3],4} → overlap {3}'),
dict(slug='dictionaries', goal='Use mappings for named records, safe lookup and frequency aggregation.',
why='Feature metadata, configurations and category counts associate stable keys with values.',
intuition='A dictionary is an index from unique hashable keys to values. Updating a key replaces its associated value.',
theory='d[key] retrieves a value or raises KeyError. d.get(key, default=None) returns the default for an absent key without inserting it. d.items() provides key/value pairs for iteration. Dictionaries preserve insertion order, but equality compares mappings rather than order. Keys must be hashable; values can be any objects. A method such as counts.get is a function accessed through its object and receives that object implicitly.',
code='counts = {}\nfor label in ["cat", "dog", "cat"]:\n    counts[label] = counts.get(label, 0) + 1\nprint(counts)\nprint(counts.get("bird", 0))\nprint("bird" in counts)', output="{'cat': 2, 'dog': 1}\n0\nFalse\n",
interpret='get returns zero for bird without changing the dictionary. Membership checks keys, not values.',
mistake='Repeated keys in a literal silently keep the last value. Do not mutate a dictionary’s size while iterating its views. get returning None cannot distinguish absence from a stored None without another check.',
compare='Use a list for positions, a dictionary for key-based lookup, a set for membership and Counter for production frequency counting.',
exercise='Count labels in ["a", "b", "a", "c", "b", "a"] and return the most frequent label.', solution='Counts are a:3, b:2, c:1. max(counts, key=counts.get) returns "a"; define a tie policy for equal counts.',
question='After d = {"x": 1}; d.get("y", 5), what is d?', answer='{"x": 1}', explanation='get reads without inserting. setdefault would insert a default for an absent key.',
mini='Build a feature schema mapping column names to expected types and validate a record against it.', math='If counts are {"a":3,"b":1}, what fraction belongs to a?', math_answer='3/(3+1) = 0.75; the denominator sums frequencies, not distinct keys.',
interview='How would you distinguish an absent key from a key storing None?', visual='key → value; unique keys, unrestricted values'),
dict(slug='functions', goal='Design functions with explicit inputs, return values, validation and testable behavior.',
why='Repeated experiment logic should be reusable and independently testable instead of copied between notebook cells.',
intuition='A function is a named computation. Parameters describe the inputs; arguments provide concrete values at a call.',
theory='def name(parameters): defines a function. return expression supplies its result and stops the call; falling off the end returns None. Positional and keyword arguments bind parameters; defaults supply omitted values. Default expressions are evaluated once when the definition executes. Local assignments do not rebind caller names, but functions can mutate passed objects. Type hints document expectations but do not enforce them at runtime.',
code='def mean(values):\n    if not values:\n        raise ValueError("mean needs at least one value")\n    return sum(values) / len(values)\n\nprint(mean([2, 4, 6]))\ndef greet(name="learner"):\n    return f"Hello, {name}"\nprint(greet())', output='4.0\nHello, learner\n',
interpret='mean returns a float because / divides. The explicit exception gives empty input a deliberate contract instead of an accidental divide-by-zero.',
mistake='def add(x, items=[]): shares one list across calls. Prefer items=None and allocate inside. Printing a value is different from returning it.',
compare='A function is called directly, such as len(items). A method belongs to an object’s interface, such as items.append(x). Pure functions are easier to test than functions with hidden state.',
exercise='Write mse(actual, predicted) that checks equal nonzero lengths and returns average squared error.', solution='Reject empty or unequal lengths; return sum((a-p)**2 for a,p in zip(actual,predicted)) / len(actual). For [1,3] and [2,3] the result is 0.5.',
question='Why is a mutable default argument dangerous?', answer='The same object is reused across calls that omit the argument.', explanation='Defaults are evaluated at definition time, not each time the function is called.',
mini='Implement validation and mean functions; write assertions for normal input, a single value and empty input.', math='For values 2,4,6, derive their arithmetic mean.', math_answer='Add to obtain 12; divide by the count 3 to obtain 4. Every observation receives weight 1/3.',
interview='What makes a function contract useful in an ML pipeline?', visual='arguments → validation → computation → return value'),
dict(slug='comprehensions', goal='Write readable list, set and dictionary comprehensions without hiding complex control flow.',
why='Data preparation often transforms or filters a collection. Comprehensions express simple operations compactly.',
intuition='Read [expression for item in data if condition] as: visit each item, keep it if the condition holds, then compute the expression.',
theory='A list comprehension eagerly builds a list. Set and dictionary comprehensions use braces. A generator expression uses parentheses and produces items lazily when consumed. The loop variable belongs to the comprehension’s own scope in Python 3. Nested clauses run left to right, like nested loops. Favor explicit loops when validation, logging or several state updates are needed.',
code='values = [-2, 0, 3]\nsquares = [x * x for x in values if x > 0]\nlookup = {x: x * x for x in values}\nprint(squares)\nprint(lookup)\nprint(sum(x * x for x in values))', output='[9]\n{-2: 4, 0: 0, 3: 9}\n13\n',
interpret='The filter removes -2 and 0 only from squares. The generator supplied to sum is consumed without materializing a separate list of squares.',
mistake='Putting an if before for means a conditional expression requiring else; putting it after for filters items. Complex nested comprehensions are difficult to debug.',
compare='A generator reduces intermediate memory but is typically consumed once. A list supports repeated traversal and indexing. NumPy vectorization has different type and broadcasting rules.',
exercise='Create {name: len(name) for name in names} for ["age", "income"], then keep only lengths above 3.', solution='The complete mapping is {"age":3,"income":6}; filtering with if len(name)>3 yields {"income":6}.',
question='What is [x if x > 0 else 0 for x in [-1, 2]]?', answer='[0, 2]', explanation='The conditional expression transforms every item; it does not filter out the negative item.',
mini='Normalize feature names and construct a dictionary of original-to-cleaned names, checking for collisions separately.', math='For two nested ranges of lengths m and n without filtering, how many outputs are created?', math_answer='m × n. Each outer item pairs with every inner item.',
interview='When does a generator expression improve memory usage?', visual='iterate → filter? → transform → collect (or yield lazily)'),
dict(slug='basic-problem-solving', goal='Decompose an analysis into a contract, small functions, edge cases and verified output.',
why='Knowing syntax is insufficient: engineering requires turning an ambiguous request into a reproducible computation.',
intuition='Work backward from a concrete example. Specify what counts as valid input, compute a small answer manually and compare the implementation against it.',
theory='Separate parsing, validation, computation and presentation. Define empty-input behavior and duplicate policy before coding. Use assertions for developer checks, not as the only user-input validation because optimized Python can disable them. Open text files using with open(path, encoding="utf-8") so resources close even after errors. Catch specific expected exceptions, not every Exception silently. Use csv.DictReader for structured CSV and avoid eval on input.',
code='def summarize(values):\n    clean = [x for x in values if x is not None]\n    if not clean:\n        raise ValueError("no observed values")\n    return {"count": len(clean), "mean": sum(clean) / len(clean)}\n\nresult = summarize([0, None, 4, 8])\nassert result == {"count": 3, "mean": 4.0}\nprint(result)', output="{'count': 3, 'mean': 4.0}\n",
interpret='Zero is retained. Only None is excluded, according to this deliberately narrow contract. Strings, NaNs and infinities require additional policy before real ingestion.',
mistake='if x discards valid zeros. zip silently truncates unequal input lengths unless strict=True is used. Broad exception suppression can produce plausible but incomplete reports.',
compare='A one-off expression may answer a question quickly; a small function with documented contracts and edge tests is safer for repeated analysis.',
exercise='Extend summarize to return minimum and maximum and test the single-item case.', solution='Use min(clean), max(clean) after the nonempty check. For [7], count is 1, mean/min/max are 7.',
question='Why should a mean function reject an empty sequence?', answer='Its denominator is zero and the arithmetic mean is undefined.', explanation='Returning zero would invent an observation and confuse missing information with a true average of zero.',
mini='Complete the CSV analysis project using the included teaching fixture; produce a count, missingness summary and group means.', math='For observed 0,4,8 and one missing entry, why is the mean 4 rather than 3?', math_answer='The observed sum is 12 and observed count is 3. Dividing by all four entries would implicitly impute zero without declaring that assumption.',
interview='What edge cases would you test before sharing a data-analysis function?', visual='problem → contract → hand example → functions → edge tests → report'),
]


def author():
    from staged_content_guard import refuse_legacy_write
    refuse_legacy_write(ROOT)
    manifest = build()
    lessons = {l['id']: l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    examples, questions, exercises = [], [], []
    for index, d in enumerate(LESSONS):
        lid = 'python-' + d['slug']
        l = lessons[lid]
        l.update(status='published', estimatedMinutes=75)
        objective = lid + '-apply'
        prereq = ', '.join(l['prerequisites']) or 'A computer or hosted Python 3 notebook; no prior programming required.'
        # Math and numerical reasoning are included only where they illuminate this concept.
        text = f'''---
id: {lid}
title: "{l['title']}"
status: published
---

# {l['title']}

## Introduction
{d['why']}

## Learning objectives
- {d['goal']} Objective ID: `{objective}`.
- Explain the expected output before running the example, then change one input and predict the effect.

## Prerequisites
{prereq}

## Why the concept exists
{d['why']}

## Real-world motivation
{d['mini']} Use the result as a small auditable step in an ML workflow, and keep raw inputs available for investigation.

## Intuitive explanation
{d['intuition']}

## Detailed theory
{d['theory']}

## Mathematical formulation
This is a programming lesson. Its relevant numerical or logical question is: {d['math']} No unrelated calculus is required.

## Explanation of every symbol
Code names refer to the values shown in the example. `=` binds a name, `==` compares values, parentheses call functions or group expressions, and square brackets construct or index sequences. Topic-specific notation is explained in the theory above.

## Step-by-step derivation
Trace the input, evaluate the expression on the right of each assignment, then update the binding or object. At a branch choose the first matching block; at a loop repeat its body per visited item. The numerical reasoning for this lesson is: {d['math_answer']}

## Solved numerical example
Question: {d['math']}

Solution: {d['math_answer']}

## Python implementation from scratch
Run this complete block under Python 3. It has no third-party dependencies.

```python
{d['code']}
```

Expected standard output:

```text
{d['output'].rstrip()}
```

## NumPy implementation
NumPy is unnecessary for this language feature. First learn the Python semantics here; compare numeric lists with typed arrays in `data-tools-broadcasting-and-vectorization`. Do not replace heterogeneous records with an array merely to use NumPy.

## Professional library implementation
The example uses Python's supported language and standard-library interfaces. {d['compare']} For this lesson a third-party framework adds no useful abstraction.

## Output interpretation
{d['interpret']}

## Visualization
```text
{d['visual']}
```
Read the diagram alongside the example; reproduce each intermediate state on paper.

## Practical implications
{d['goal']} In a real pipeline, record the input contract and test the boundary conditions before processing a full dataset.

## Assumptions
Examples run in Python 3 with exactly the stated inputs. They are small teaching cases, not measurements of model quality or production throughput.

## Advantages
{d['intuition']} Making these semantics explicit helps explain and debug the program rather than relying on trial and error.

## Limitations
{d['compare']} The example demonstrates one bounded task; it does not validate arbitrary external input.

## Common mistakes
{d['mistake']}

## Comparison with alternatives
{d['compare']}

## Coding exercises
1. `{lid}-coding`: {d['exercise']}
2. `{lid}-debug`: Change one line in the example to trigger the mistake described above. Explain the cause and repair it. Preserve the original passing example.

Worked solution for exercise 1: {d['solution']}

Debugging guidance: {d['mistake']} Your repair must preserve the stated input/output contract; include the failing case and a corrected assertion.

## Mathematical exercises
`{lid}-reasoning`: {d['math']}

Answer and reasoning: {d['math_answer']}

## Quiz with answer explanations
`{lid}-quiz`: {d['question']}

Answer: {d['answer']}

Explanation: {d['explanation']}

## Real-world mini-project
{d['mini']} Deliver a runnable script, one normal input, one boundary input and a paragraph explaining the result. Assessment: correct result (40%), edge handling (30%), clarity (20%), reproducibility (10%). This is a practice brief, not a completed library project.

## Interview questions
{d['interview']}

Answer guidance: use the exact behavior in this lesson, give a concrete counterexample and describe a test that would catch the mistake.

## Revision summary
{d['goal']} {d['mistake']}

## Further reading
- [Official Python tutorial](https://docs.python.org/3/tutorial/): authoritative syntax and language behavior; consult the relevant control-flow, data-structures or input/output chapter.
- [Built-in functions](https://docs.python.org/3/library/functions.html): signatures and return contracts.
- Local reference: `references/python-builtins.md`.
'''
        # MDX treats bare braces as JavaScript and '<' as JSX. Escape prose,
        # leaving fenced examples and inline code byte-for-byte unchanged.
        parts = re.split(r'(```[\s\S]*?```|`[^`\n]*`)', text)
        text = ''.join(part if i % 2 else part.replace('{', r'\{').replace('}', r'\}').replace('<', '&lt;') for i,part in enumerate(parts))
        path = ROOT / l['path']; path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text, encoding='utf-8', newline='\n')
        examples.append(dict(id=lid+'-example', lesson=lid, code=d['code'], stdout=d['output'], dependencies=[]))
        questions.append(dict(id=lid+'-quiz', type='output-prediction', prompt=d['question'], answer=d['answer'], explanation=d['explanation'], difficulty='intermediate', lesson=lid, learningObjective=objective))
        for suffix, kind, prompt, answer in [('coding','coding',d['exercise'],d['solution']),('reasoning','mathematical',d['math'],d['math_answer']),('debug','debugging',d['mistake'],'Repair the specified mistake and show a failing case followed by a passing assertion. '+d['mistake'])]:
            exercises.append(dict(id=lid+'-'+suffix, type=kind, prompt=prompt, answer=answer, explanation=d['theory'], difficulty='beginner' if suffix!='debug' else 'intermediate', lesson=lid, learningObjective=objective))
    (ROOT/'quizzes').mkdir(exist_ok=True)
    for name, value in [('python-topic.json',questions),('python-exercises.json',exercises),('python-examples.json',examples)]:
        (ROOT/'quizzes'/name).write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8', newline='\n')
    (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8', newline='\n')
    build()  # Synchronize track mirrors and graph while preserving authored entries.
    from lesson_upgrade_tools import restore_sources,refresh_examples
    restore_sources()
    refresh_examples()


if __name__ == '__main__':
    author()
