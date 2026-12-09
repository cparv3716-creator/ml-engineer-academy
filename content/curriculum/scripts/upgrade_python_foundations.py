"""Thirteen inspected first-fortnight lessons, with topic-specific trace/hint feedback."""
from upgrade_pilot import augment


def profile(intuition,internal,trace,exercise,debug,question,options,correct,feedback):
    return dict(intuition=intuition,internal=internal,trace=trace,exercise=exercise,debug=debug,check=(question,options,correct,feedback))


PROFILES={
'python-python-introduction':profile(
 'Source is a recipe and the interpreter is the cook. Saving a recipe is different from following its instructions. In this example each printed line has a specific source expression.',
 'Expressions such as samples*features compute a value. print writes a representation and returns None. A statement can therefore have an observable effect without returning the number it displays. Execution order and indentation are part of behavior.',
 'Twelve rows times three feature columns gives thirty-six values. The console first shows cells: 36, then int because samples refers to an integer. Increasing only features to four changes thirty-six to forty-eight; it does not change the type of samples.',
 'Predict print(print(3)). Hint 1: evaluate the inner call first. Hint 2: distinguish printed output from return value. Worked solution: the inner call prints three and returns None; the outer call prints None on its own line.',
 'Do not type Python statements into a PowerShell prompt and assume they run as Python. Use an interpreter or an explicitly selected notebook kernel, then rerun from a clean state.',
 'What does opening a .py file in an editor do by itself?',['Executes all source lines.','Displays editable source without necessarily executing it.','Trains a model automatically.'],1,'The editor displays text. Running requires an interpreter invocation, which an editor button may perform as a separate action.'),
'python-installation-and-environment-setup':profile(
 'An editor is a dashboard, not the engine. The selected interpreter determines package lookup and language behavior; a notebook can use an engine different from a terminal.',
 'An environment contains interpreter-related configuration and packages. Invoking that interpreter with -m pip ties installation to the intended runtime. Activation changes shell lookup convenience; direct interpreter paths work without activation.',
 'The supplied check prints major version three and True for the existence of the running interpreter file. It does not prove that a package installed by another pip belongs to this environment. Compare sys.executable in the notebook and terminal locally.',
 'Diagnose an import failure after pip reports success. Hint 1: inspect interpreter identity. Hint 2: run its -m pip --version. Worked solution: choose the same environment for installation and notebook kernel, then restart/retry under that interpreter.',
 'Do not commit the virtual environment or credentials. Recreating packages from an explicit record is different from copying a machine-specific environment directory.',
 'Which command reliably targets the chosen interpreter?',['A random pip executable found first on PATH.','The chosen Python executable followed by -m pip.','Changing the editor font.'],1,'The interpreter launches its own pip module; a bare pip command may resolve to another environment.'),
'python-data-types-and-type-conversion':profile(
 'Text that looks numeric is still text until parsed. A missing measurement, numeric zero and the string zero are three different states with different operations.',
 'int and float conversions parse specific syntax and may raise. bool checks truthiness rather than interpreting English text. Binary float stores rounded finite representations; display rounding changes presentation, not the underlying arithmetic model.',
 'int("12") produces twelve, then adding three gives fifteen. bool("False") is True because that string is nonempty; bool("") is False. int(-3.9) is -3, not -4. None remains an explicit absence marker.',
 'Parse an empty field without losing valid zero. Hint 1: test the empty string before float conversion. Hint 2: never use if not value to remove numeric zeros. Worked solution: return None only for the defined missing representation, otherwise parse and validate a finite numeric value.',
 'int("3.5") raises ValueError; silently substituting zero would hide malformed data. A field containing nan can parse as float but still violate a finite-measurement contract.',
 'What does bool("0") return?',['False because the characters mean zero.','True because the string is nonempty.','None.'],1,'Truthiness depends on the string object being empty or nonempty, not numeric interpretation.'),
'python-operators':profile(
 'Parentheses show the intended assembly order. Operators with the same printed symbol can also mean different operations for different operand types.',
 'Division, floor division and remainder answer different questions. For integer a,b with nonzero b, a=b*(a//b)+(a%b). Short-circuit Boolean operations can avoid evaluating an unsafe later expression; and/or return selected operands, not always booleans.',
 'Seven divided by two is 3.5, floor division gives three and remainder one. For minus seven and divisor two, floor quotient is minus four and remainder one. Multiplication before addition gives fourteen for 2+3*4, while parentheses give twenty for (2+3)*4.',
 'Plan batches for 103 rows at width sixteen. Hint 1: use quotient and remainder separately. Hint 2: include one partial batch only if remainder is nonzero. Worked solution: six full batches, seven leftovers and seven batches in total.',
 'The caret is XOR, not power. Unary minus and exponentiation have different precedence: -2**2 is -4; (-2)**2 is four. Add explicit parentheses when the intended grouping matters.',
 'What pair satisfies -7=2*q+r under Python floor division?',['q=-3,r=-1','q=-4,r=1','q=3,r=1'],1,'Floor division rounds the quotient downward; the associated remainder makes the exact identity hold.'),
'python-conditions':profile(
 'A chain chooses the first applicable route. Independent if statements instead ask several separate questions and can take multiple routes.',
 'Validation belongs before the business rule. The supplied chain rejects out-of-range values, then uses inclusive review/watch thresholds. Truthiness is not a range test and cannot distinguish a valid zero score from an absent value.',
 'At 0.7 the result is review because equality is included. At 0.699 it is watch; at 0.3 watch; at 0.299 pass; at 1.1 invalid. Lowering a threshold can only enlarge the selected set on fixed valid scores.',
 'Write boundary fixtures before editing the chain. Hint 1: test just below each threshold. Hint 2: include exact equality. Worked solution: 0,0.299 -> pass; 0.3,0.699 -> watch; 0.7,1 -> review. Preserve invalid-input behavior separately.',
 'Do not replace the chain with independent if statements without considering overlap. For nonfinite inputs define a rejection policy instead of assuming ordinary comparisons establish validity.',
 'Which score enters the review branch at threshold 0.7?',['Only values strictly greater than 0.7.','Values at least 0.7 after validation.','Every truthy object.'],1,'The comparison is inclusive and runs after the probability-range validation.'),
'python-strings':profile(
 'A string is a sequence of Unicode text, not a numeric measurement or a mutable character buffer. Cleaning creates new strings under an explicit text policy.',
 'strip removes boundary characters, lower/casefold choose a case policy, slices exclude the stop, split returns pieces and join combines strings. Formatting with two decimals creates display text; it does not alter the stored numeric result.',
 'The raw label has two spaces on each side. strip then lower produces model a. Positions zero through four produce model. Joining train and test with a pipe produces train|test. Formatting 0.875 to two decimals displays 0.88.',
 'Remove the exact prefix train_ from train_age. Hint 1: strip treats its argument as a character set. Hint 2: choose an exact-prefix operation. Worked solution: removeprefix("train_") returns age without repeatedly stripping unrelated endpoint letters.',
 'Calling replace without storing its return does not mutate the old string. Avoid deleting punctuation or negation in text models without task evidence.',
 'What does "abc"[1:3] select?',['ab','bc','bcd'],1,'Start one is included and stop three excluded, so positions one and two give bc.'),
'python-lists':profile(
 'A list is an ordered collection of object references. An operation can change the existing collection or return a new collection; know which before assigning its result.',
 'append adds one item and returns None; extend iterates over supplied items. sorted returns a new ordered list, whereas sort mutates and returns None. A slice makes another outer list but nested objects can still be shared.',
 'Starting [3,1,2], append four gives [3,1,2,4]. The last item is four; slice [1:3] gives [1,2]. sorted gives [1,2,3,4], while the original stays [3,1,2,4]. Printing the result of append five displays None even though the list changed.',
 'Create three independent row lists. Hint 1: list repetition repeats references. Hint 2: construct each row in a loop/comprehension. Worked solution: [[0,0] for _ in range(3)] gives independent rows; mutating the first must not change the second.',
 'scores=scores.append(5) rebinds scores to None. Repair it by using the mutation as a standalone statement. A shallow copy is insufficient when nested mutable rows must be independent.',
 'What does [1,2]*2 mean?',['Elementwise values [2,4].','Repeated sequence [1,2,1,2].','A two-by-two numeric matrix.'],1,'Python sequence multiplication repeats entries; NumPy array scaling is a different operation.'),
'python-tuples':profile(
 'A tuple fixes which object references occupy its positions. It does not place an unchangeable shield around every object it contains.',
 'The comma creates a tuple; parentheses can merely group an expression. Unpacking requires compatible item count. Hashability depends on every nested item, so a tuple containing a list cannot become a dictionary key.',
 'Shape (3,2) unpacks into three rows and two columns, yielding six cells. The record tuple contains a mutable list: appending 0.9 changes that list even though the tuple still points to the same two objects. (3,) is a tuple; (3) is an integer.',
 'Predict the effect of record[1].append(1.0). Hint 1: distinguish tuple slot assignment from inner mutation. Hint 2: the inner object is a list. Worked solution: the list grows; assigning record[1]=another_list would instead fail because tuple slots cannot be rebound.',
 'Do not infer deep immutability from tuple type. For dictionary keys, also test hashability of every contained value.',
 'Which value is a one-element tuple?',['(3)','(3,)','[3]'],1,'The trailing comma makes the tuple; brackets create a list.'),
'python-sets':profile(
 'A set records membership, not a repeat count or a promised display order. It is useful for checking shared entities between training and test sets.',
 'Members must be hashable. Intersection returns overlap, union membership in either input and difference membership only on the left. Equal numeric values can share a membership slot even if their Python types differ. Sort only for deterministic display, not because a set has sequence positions.',
 'For training IDs `{1,2,3}` and test IDs `{3,4}`, intersection is `{3}`, signaling overlap. Union has four IDs and train-minus-test has `{1,2}`. Repeated [1,1,2] yields two distinct members.',
 'Find train/test entity leakage. Hint 1: compute intersection. Hint 2: its emptiness is the relevant invariant. Worked solution: an intersection containing three is not disjoint; the split violates an entity-isolation requirement even when rows differ.',
 'An empty brace pair constructs a dictionary, not a set. Use set() for an empty set. Never rely on set iteration as stable row alignment.',
 'Why does len({True,1,1.0}) equal one?',['The values compare equal with compatible hashes.','Sets preserve three numeric types separately.','A set cannot contain numbers.'],0,'These keys represent equal membership values under Python equality/hash semantics.'),
'python-dictionaries':profile(
 'A dictionary associates stable keys with values. A missing key is different from an observed value of zero, and reading a default does not automatically create a key.',
 'get(key,default) reads without inserting; setdefault can insert. items yields key/value pairs. Assignment updates one key. Insertion order is preserved, while equality compares mappings rather than requiring identical insertion sequences.',
 'The counter sees cat then dog then cat. Its states are cat:1, then cat:1/dog:1, then cat:2/dog:1. get("bird",0) returns zero but bird in counts remains False.',
 'Count labels without a missing-key exception. Hint 1: read the current count with default zero. Hint 2: assign the incremented result. Worked solution: counts[label]=counts.get(label,0)+1. Check both repeated and first-seen labels.',
 'Do not equate a default return with insertion or use a mutable list as a key. Updating values while inspecting records should preserve the intended key contract.',
 'After reading d.get("missing",5), what changes?',['The missing key is inserted.','Nothing is inserted; the call returns five.','Every value becomes five.'],1,'get is a read operation with a fallback, unlike setdefault.'),
'python-functions':profile(
 'A function turns a repeated procedure into an explicit input/output contract. Returning a value is different from printing it or mutating a caller-owned object.',
 'Definition creates the function; its body executes on a call. Parameters bind arguments locally. return stops the call; falling through returns None. Default expressions are evaluated when the definition runs, which explains shared mutable defaults.',
 'mean([2,4,6]) sums twelve over three items and returns 4.0. mean([]) deliberately raises instead of inventing zero. greet() uses its default learner string and returns Hello, learner.',
 'Repair a function using items=[] as a growing default. Hint 1: the same default is reused. Hint 2: allocate per call only when missing. Worked solution: use items=None, then create [] inside when items is None. Test two calls separately.',
 'Type hints do not enforce runtime validation by themselves. Check public input assumptions explicitly, and avoid silently catching all exceptions to return an arbitrary number.',
 'When is a default expression evaluated?',['Every call, before parameters bind.','When the function definition executes.','Only when printed.'],1,'The created default object is reused for later calls that omit the argument.'),
'python-comprehensions':profile(
 'A comprehension is a compact loop expression. Keep it when one transformation and optional filter are clearer than a longer block; use an explicit loop when several state changes need explanation.',
 'A trailing if filters items out, while an if/else in the expression transforms every visited item. List comprehensions are eager; a generator expression computes items as consumed. Nested clauses run left to right like nested loops.',
 'For [-2,0,3], filtering x greater than zero then squaring leaves [9]. The dictionary retains all three keys with squares 4,0,9. Summing the generator of all squares gives thirteen.',
 'Expand [x*x for x in values if x>0] into a loop. Hint 1: initialize an empty list once. Hint 2: test before append. Worked solution: visit each value, append its square only when positive. For the supplied values the result is [9].',
 'Do not confuse replacing negatives with filtering negatives out. Avoid comprehensions whose side effects or nested branches make evaluation order difficult to explain.',
 'What is [x if x>0 else 0 for x in [-1,2]]?',['[2]','[0,2]','[-1,2]'],1,'The conditional expression produces one output for every input; it does not remove the first item.'),
'python-basic-problem-solving':profile(
 'Define the answer and rejected inputs before selecting syntax. Separate parsing, validation, computation and presentation so a wrong result can be localized.',
 'The summary excludes None explicitly, not every falsey value. It rejects an empty observed set before division. Assertions check developer expectations; public validation uses exceptions because optimized Python can disable assert statements.',
 'For [0,None,4,8], observed values are [0,4,8], count three, sum twelve and mean four. Keeping zero is required. Removing falsey values would leave [4,8] and a different mean of six.',
 'Write a test for [0,None]. Hint 1: zero is a valid observation. Hint 2: count only excluded None. Worked solution: count one and mean zero. A list containing only None should raise the stated no-observed-values error.',
 'Do not use eval for input parsing or return zero after every unexpected exception. A plausible number can conceal an invalid input contract.',
 'Why must an all-missing input follow an explicit error/null policy?',['Its observed mean is undefined.','Every missing value is always zero.','The program should guess a target.'],0,'With no observed values the denominator is zero; a fabricated numeric mean hides absence.')
}


if __name__=='__main__':
    for lid,activity in PROFILES.items(): augment(lid,activity,stage='python-foundations-13')
