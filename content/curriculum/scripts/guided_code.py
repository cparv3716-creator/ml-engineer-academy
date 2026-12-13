"""Explain actual Python statements for reviewed, trusted educational examples.

Annotations describe Python semantics. Topic-specific mathematics and numerical
interpretation are authored separately; these annotations do not certify them.
"""
import ast
import re


def expression(node):
    text=ast.unparse(node)
    return text if len(text)<=150 else text[:147]+'...'


def explain_call(node):
    name=expression(node.func)
    leaf=name.rsplit('.',1)[-1]
    details={
      'array':'Construct a NumPy array from the shown values; dtype controls numeric or string representation and the permitted operations.',
      'asarray':'Convert the supplied input to an array; storage sharing depends on its existing type and dtype.',
      'mean':'Average over the stated axis or collection. Check whether the denominator counts rows, columns or observed values.',
      'sum':'Add the selected values. Its axis or generator determines which observations contribute.',
      'zeros':'Allocate zeros with the specified shape; these initialize state rather than representing missing measurements.',
      'ones':'Allocate ones of the stated shape, often for a bias column or a controlled fixture.',
      'zeros_like':'Allocate a zero-valued array matching the reference shape and dtype.',
      'reshape':'Change the axis layout while preserving element count; the new shape is part of the contract.',
      'ravel':'Create a one-dimensional view or copy as needed; verify row alignment after flattening.',
      'column_stack':'Combine the supplied vectors into columns, retaining the same row correspondence.',
      'read_csv':'Parse the stated CSV with column and missing-value rules; inspect the resulting schema before modeling.',
      'DataFrame':'Construct a labeled table from the supplied records/columns; row and column labels matter.',
      'Series':'Construct a labeled one-dimensional sequence; later arithmetic can align by labels.',
      'groupby':'Partition rows by the specified key; subsequent aggregation defines one result per group.',
      'agg':'Apply the named reductions and preserve their distinct denominator semantics.',
      'merge':'Match explicit keys; the validation/cardinality policy prevents unintended row multiplication.',
      'fit':'Learn estimator or transformation state from these inputs. Verify these are permitted training data.',
      'transform':'Apply already-fitted transformation state; this should not refit on validation or inference rows.',
      'predict':'Apply the fitted prediction rule to these rows without learning from their targets.',
      'predict_proba':'Return class-probability estimates in the estimator\'s class order; calibration is a separate check.',
      'fit_transform':'Learn transformation state and apply it to the same permitted training input.',
      'append':'Mutate the existing list by adding this item; every alias to that list sees the change.',
      'copy':'Create an explicit copy under this object\'s copy semantics; nested objects or buffers may need further care.',
      'range':'Generate the stated integer progression with an excluded stop; this controls iteration count.',
      'enumerate':'Visit each item with its index, beginning at the explicit or default start.',
      'zip':'Pair iterables positionwise; strict=True rejects mismatched lengths, while ordinary zip stops at the shortest.',
      'len':'Count items in the supplied object; confirm this is the intended denominator or axis length.',
      'print':'Write these values to standard output; print returns None rather than a transformed value.',
      'float':'Parse or convert to floating point; invalid text raises and nonfinite results need an explicit policy.',
      'int':'Convert to an integer under Python\'s conversion rules, including truncation toward zero for floats.',
      'open':'Open the stated resource under its encoding/mode policy; a context manager should own cleanup.',
      'execute':'Run the fixed SQL structure with separately supplied parameter values; inspect query cardinality.',
      'executemany':'Execute the parameterized statement for each supplied record, preserving value/SQL separation.',
      'fetchone':'Read one result row or None; check whether the query contract guarantees a row.',
      'fetchall':'Read the complete result rows; large outputs may need bounded iteration.',
      'allclose':'Compare numerical values under absolute/relative tolerances rather than assuming exact floating equality.',
      'assert_allclose':'Check actual numerical results against the stated independent reference with explicit/default tolerance.',
      'assert_array_equal':'Require the stated exact elementwise values and shape; this is a behavioral check.',
      'default_rng':'Create a local seeded random generator so the example does not depend on hidden global RNG state.',
      'normal':'Generate values from the stated Gaussian sampling rule; generated data are not real observations.',
      'uniform':'Generate values from the specified uniform range under this random generator.',
      'lstsq':'Solve least squares using a numerical decomposition rather than explicitly inverting normal equations.',
      'maximum':'Select the elementwise larger value, implementing a ReLU or bound in this example.',
      'exp':'Exponentiate the values; inspect overflow risk and whether logits should first be shifted.',
      'log':'Take natural logarithms; zero/negative inputs require a valid mathematical policy.',
      'logaddexp':'Evaluate a stable log sum of exponentials, avoiding naive overflow in logit-based calculations.',
      'expit':'Evaluate a numerically stable sigmoid mapping from logits to values between zero and one.',
      'backward':'Accumulate automatic gradients through the executed graph; this does not update parameters.',
      'zero_grad':'Clear previously accumulated parameter gradients before the intended fresh optimization step.',
      'step':'Apply this object\'s step rule; distinguish optimizer updates from environment transitions.',
      'eval':'Switch module training/evaluation behavior; gradient recording is controlled separately.',
    }
    return details.get(leaf,f'Call `{name}` with the shown arguments. Its result is used here under the surrounding lesson\'s stated input/output contract.')


def is_generator(node):
    """Find yield in this function, excluding nested definitions' bodies."""
    pending=list(node.body)
    while pending:
        child=pending.pop()
        if isinstance(child,(ast.Yield,ast.YieldFrom)): return True
        if isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Lambda)): continue
        pending.extend(ast.iter_child_nodes(child))
    return False


def explain(node):
    if isinstance(node,(ast.Import,ast.ImportFrom)):
        return 'Execute `'+expression(node)+'` to load and bind the named module or objects. Imported top-level code may run; the later calls shown in this example wait for their own statements.'
    if isinstance(node,(ast.Assign,ast.AnnAssign)):
        targets=node.targets if isinstance(node,ast.Assign) else [node.target]
        names=', '.join(expression(t) for t in targets); value=node.value
        mutating=any(isinstance(t,(ast.Attribute,ast.Subscript)) for t in targets)
        prefix=(f'Evaluate the right-hand side, then assign it to `{names}`. This attribute/item assignment can mutate an existing object visible through other references. ' if mutating else f'Evaluate the right-hand side and assign it to the shown name(s) `{names}`. ')
        if isinstance(value,ast.Call): return prefix+explain_call(value)
        if isinstance(value,(ast.ListComp,ast.SetComp,ast.DictComp,ast.GeneratorExp)):
            return prefix+'The comprehension visits its input and computes one item per included iteration; a generator defers item computation until consumption.'
        if isinstance(value,ast.BinOp):
            operation={ast.Add:'add',ast.Sub:'subtract',ast.Mult:'multiply',ast.Div:'divide',ast.MatMult:'matrix-multiply',ast.Pow:'raise to a power',ast.FloorDiv:'floor-divide',ast.Mod:'take the remainder of'}.get(type(value.op),'combine')
            return prefix+f'This expression uses `{operation}` on `{expression(value.left)}` and `{expression(value.right)}`; grouping and shapes determine the mathematical operation.'
        if isinstance(value,ast.Subscript): return prefix+'Select the indicated key/index/slice; label, position and view/copy semantics follow the source object\'s API.'
        return prefix+'Assignment does not generally deep-copy mutable objects; later rebinding and in-place mutation have different effects.'
    if isinstance(node,ast.AugAssign): return f'Update `{expression(node.target)}` using `{expression(node.value)}`. This augmented operation can mutate an array/object in place; other aliases may observe it.'
    if isinstance(node,ast.Assert): return f'Check the independently stated condition `{expression(node.test)}`. False raises AssertionError and exposes a mismatch with the expected result; assertions are educational checks, not input-security controls.'
    if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
        parameters=ast.unparse(node.args)
        prefix=f'Define `{node.name}({parameters})`. '
        if isinstance(node,ast.AsyncFunctionDef):
            return prefix+('Calling creates an async generator; its body advances during asynchronous iteration.' if is_generator(node) else 'Calling creates a coroutine; its body runs when awaited or scheduled, rather than completing immediately at the call.')
        if is_generator(node): return prefix+'Calling creates a generator iterator; its body starts on the first next/iteration request and resumes between yields.'
        return prefix+'A call binds its arguments and executes the body. Referenced globals and captured closure state still follow Python name lookup; defining the function does not call it.'
    if isinstance(node,ast.Return): return 'Return '+(f'`{expression(node.value)}` to the caller' if node.value else 'None to the caller')+' and stop this function call; later statements in this call do not run.'
    if isinstance(node,(ast.For,ast.AsyncFor)): return f'Visit `{expression(node.iter)}` one item at a time, binding `{expression(node.target)}`. The indented body repeats; initialize accumulators outside when they must persist.'
    if isinstance(node,ast.While): return f'Repeat while `{expression(node.test)}` is true. The body must make progress toward a stopping condition or use an intentional bound.'
    if isinstance(node,ast.If): return f'Test `{expression(node.test)}` and execute only its selected branch. The equality/boundary convention affects which cases enter this path.'
    if isinstance(node,(ast.With,ast.AsyncWith)): return 'Enter the stated context manager, which owns resource or mode cleanup even when the body raises. The indented block uses that controlled scope.'
    if isinstance(node,ast.Try): return 'Run the protected block and handle only the named failure cases; a missing expected exception should remain visible rather than silently passing.'
    if isinstance(node,ast.Raise): return 'Raise '+(f'`{expression(node.exc)}`' if node.exc else 'the active exception')+' to reject a violated contract; this is deliberate error behavior, not a numeric prediction.'
    if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call): return explain_call(node.value)
    if isinstance(node,ast.Expr) and isinstance(node.value,(ast.Yield,ast.YieldFrom)):
        return ('Delegate yielding to the stated iterable, suspending and resuming this generator as items are requested.' if isinstance(node.value,ast.YieldFrom) else 'Yield the stated value to the consumer and suspend this generator with its local state retained; the next request resumes after this point.')
    if isinstance(node,ast.Expr) and isinstance(node.value,ast.Constant) and isinstance(node.value.value,str):
        return 'This string literal is documentation when it is the first statement of a module, class or function; it does not print output or call the documented function.'
    if isinstance(node,ast.ClassDef): return f'Define class `{node.name}` and its attribute/method behavior; constructing an object is a later operation.'
    if isinstance(node,ast.Break): return 'Exit the nearest loop immediately; later iterations are skipped.'
    if isinstance(node,ast.Continue): return 'Skip the remainder of this loop iteration and proceed to the next one.'
    if isinstance(node,ast.Pass): return 'Perform no operation in this branch; the surrounding handler or class still has the stated control-flow meaning.'
    if isinstance(node,ast.Delete): return 'Remove the stated name, item or attribute; this does not necessarily destroy an object still referenced elsewhere.'
    return 'Execute this statement in the current scope and follow the surrounding indentation; its state is checked by the example\'s stated assertions.'


def walkthrough(code):
    tree=ast.parse(code); candidates=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.stmt) and hasattr(node,'lineno'):
            candidates.append(node)
    steps=[]
    for number,line in enumerate(code.splitlines(),1):
        if not line.strip(): continue
        if line.lstrip().startswith('#'):
            explanation='Author note: '+line.lstrip()[1:].strip()
        elif line.lstrip().startswith('@'):
            explanation='Evaluate this decorator expression as the definition executes. Decorators wrap or replace the newly defined callable/class; stacked decorators apply from the inside outward, separately from later calls.'
        elif line.strip().startswith('except '):
            explanation='Handle the exception type named in this clause if it arose in the protected try suite. The indented handler runs only on that matching failure path.'
        elif line.strip()=='finally:':
            explanation='Enter cleanup as control leaves the try construct, on ordinary or exceptional paths under normal interpreter execution; cleanup does not prove the work succeeded.'
        else:
            local=[n for n in candidates if n.lineno<=number<=getattr(n,'end_lineno',n.lineno)]
            exact=[n for n in local if n.lineno==number]
            chosen=min(exact or local,key=lambda n:getattr(n,'end_lineno',n.lineno)-n.lineno) if local else None
            explanation=explain(chosen) if chosen else 'Continue the expression or control-flow clause begun above; parentheses/indentation keep it within that same operation.'
            if isinstance(chosen,ast.Return):
                scopes=[n for n in candidates if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.lineno<=number<=n.end_lineno]
                scope=min(scopes,key=lambda n:n.end_lineno-n.lineno) if scopes else None
                if scope and is_generator(scope):
                    explanation=('End this asynchronous generator and signal completion to async iteration; it does not emit another yielded item.' if isinstance(scope,ast.AsyncFunctionDef) else 'End this generator rather than yielding another item. An ordinary generator return value becomes StopIteration.value; normal iteration stops and does not emit it as a yielded result.')
            if line.strip()=='else:':
                if isinstance(chosen,ast.Try): explanation='Run this try-else suite only if the protected try suite completed without an exception; it is separate from the exception handlers.'
                elif isinstance(chosen,(ast.For,ast.While)): explanation='Run this loop-else suite only if the loop ended without executing break; it is not an ordinary per-iteration branch.'
                else: explanation='Enter the alternative branch because the preceding if/elif conditions did not select their suites; the condition is not reevaluated here.'
        steps.append(dict(lineStart=number,lineEnd=number,explanation=explanation))
    return steps


def readable(code):
    """Expand compact statements while retaining original author comments."""
    if ';' not in code and not re.search(r'^\s*(for|if|while|def) .*:\S',code,re.M):
        return code
    comments=[line.lstrip() for line in code.splitlines() if line.lstrip().startswith('#')]
    formatted=ast.unparse(ast.parse(code))
    return ('\n'.join(comments)+'\n' if comments else '')+formatted
