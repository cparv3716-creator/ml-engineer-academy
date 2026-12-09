from records import lesson,write
REF=[('Python standard library','https://docs.python.org/3.12/library/index.html')]
units=[]
def add(name,**kw):units.append(lesson('development-'+name,reference=kw.pop('reference',REF),**kw))

add('computer-fundamentals',intro='A computer runs instructions on represented data. Distinguish source code, interpreter execution, memory and persistent storage before working with a data-science environment.',intuition='A saved recipe is source code; running the recipe is a process; ingredients held on the workbench are working memory.',theory='A program is instructions expressed in a language; a process is a running instance with memory and operating-system resources. Python source is text interpreted by a Python implementation, with compilation steps such as bytecode in conventional CPython. Hardware ultimately works with bits, while encodings map text to bytes. A byte is eight bits; a character, code point and displayed grapheme are not interchangeable units. RAM holds active data and is not the same as a saved file on persistent storage. A variable name is a Python binding, not a permanent disk record. Input can come from files, arguments or devices; output may be text, a file or an explicit API result. Exceptions and exit statuses signal failures differently from printed messages. Learn to reproduce a tiny calculation in a saved script before interpreting a long notebook as a durable system.',code='''text = "café"
encoded = text.encode("utf-8")
assert len(text) == 4 and len(encoded) == 5
assert encoded.decode("utf-8") == text
assert 2**8 == 256
values = [2,4,6]
assert sum(values)/len(values) == 4''',library='''import sys, platform
assert sys.version_info.major == 3
assert isinstance(sys.executable, str) and len(sys.executable) > 0
assert platform.system() in {"Windows","Linux","Darwin","Java"} or bool(platform.system())''',result='The four-code-point word café occupies five UTF-8 bytes. Python calculates mean 4 and identifies a real interpreter path without printing machine-specific information.',reasoning='Eight bits permit 2 to the power 8, or 256, distinct bit patterns. This count does not imply that every encoded character occupies one byte.',exercise='Round-trip a short Unicode value through UTF-8 and preserve its exact content.',solution='Encode with an explicit encoding and decode with the same contract.',solution_code='''message = "data → model"
payload = message.encode("utf-8")
assert payload.decode("utf-8") == message
assert isinstance(payload, bytes) and isinstance(message, str)''',quiz='Does assigning a Python variable automatically save it to a durable file? A: yes; B: no.',explanation='A binding in process memory and an explicitly written file are separate states.',mistakes='Do not equate characters with bytes, source code with a running process or a notebook output with durable saved input.',application='Write a small script that reads declared inputs, computes a result and explicitly saves only the intended artifact.',limits='The examples illustrate representation and interpreter identity, not processor architecture internals or hardware performance.',compare='A script provides a repeatable instruction sequence; a notebook supports interactive exploration but requires careful state and save management.')

add('cpu-ram-storage-and-gpu',intro='CPU, RAM, storage and GPU play different roles in a machine-learning workload. Estimate data size before interpreting a slow program as a need for more compute.',intuition='Storage is the archive, RAM is the active workspace, the CPU runs general instructions and a GPU can accelerate suitable parallel kernels.',theory='A CPU executes general-purpose control and computation. RAM stores active working sets and temporary arrays; exhausting it can trigger paging or an allocation failure. Storage keeps durable files and has different latency/bandwidth characteristics. A GPU executes supported parallel workloads with its own memory constraints; transferring data and launching kernels introduces overhead. Installing a library does not prove that GPU kernels are available or used. Array memory depends on element count and dtype width, while model training may need additional gradients, optimizer state, activations and temporary buffers. Decimal GB and binary GiB differ, so label estimates. Contiguous data and suitable vectorized algorithms can matter more than hardware choice. Measure representative workloads and memory peaks; a small matrix product is an API correctness check, not a benchmark or proof of accelerator use.',code='''import numpy as np
array = np.zeros((1000,20), dtype=np.float64)
assert array.size == 20000 and array.itemsize == 8
assert array.nbytes == 160000
smaller = array.astype(np.float32)
assert smaller.nbytes == 80000''',library='''import numpy as np
x = np.array([[1.,2.],[3.,4.]])
assert (x@x).tolist() == [[7.,10.],[15.,22.]]
assert x.nbytes == 32
# This is a CPU NumPy calculation; no GPU execution is claimed.''',result='The 1000-by-20 float64 data buffer uses 160000 bytes; float32 uses 80000 bytes. The matrix product is checked without a speed claim.',reasoning='1000*20 elements times 8 bytes equals 160000 bytes. Two equally sized temporaries would add 320000 data bytes beyond the original, excluding library/process overhead.',exercise='Estimate the raw bytes for a proposed feature matrix before allocating it.',solution='Multiply row count, feature count and dtype item size using integers.',solution_code='''import numpy as np
rows, columns = 100000, 50
bytes_required = rows*columns*np.dtype("float32").itemsize
assert bytes_required == 20000000
assert bytes_required/(1024**2) > 19''',quiz='Does a GPU automatically accelerate every small Python loop? A: yes; B: no.',explanation='The workload must use supported kernels, and transfer/launch overhead can dominate small tasks.',mistakes='Do not equate disk capacity with available RAM, omit temporary arrays or describe a CPU NumPy result as GPU computation.',application='Prepare a memory budget for one batch, its transformed copy and expected temporary arrays.',limits='Raw nbytes excludes container overhead and peak temporaries. Hardware-specific throughput must be measured on the actual system.',compare='Improve algorithm/data layout first; choose CPU/GPU and storage based on measured workload and memory requirements, not device labels.')

add('operating-system-basics',intro='The operating system manages processes, files, permissions and environment configuration. Understand which settings a Python process inherits and what it can change locally.',intuition='A process runs inside a managed workspace with its own current directory, environment and resource handles.',theory='A process has a current working directory used to resolve relative paths, and environment variables inherited when it starts. Updating a child process’s environment does not automatically change the parent shell. A process exit code is separate from text printed to stdout or stderr; zero conventionally signals success, while nonzero indicates a failure under the program’s contract. Permissions control access but differ across operating systems; a successful read on one machine does not prove portable access elsewhere. Prefer Python APIs and explicit argument arrays over shell-dependent command strings. Use timeouts for child processes and capture diagnostic streams deliberately. Avoid relying on a developer’s current directory, PATH or secret-bearing environment variables without configuration. A child process is not automatically a security sandbox for untrusted code.',code='''import os, sys, subprocess
environment = dict(os.environ)
environment["LESSON_FLAG"] = "visible-to-child"
result = subprocess.run([sys.executable,"-I","-c","import os; assert os.environ['LESSON_FLAG']=='visible-to-child'"], env=environment, capture_output=True, text=True, timeout=20)
assert result.returncode == 0 and result.stdout == ""
assert os.environ.get("LESSON_FLAG") != "visible-to-child"''',library='''import subprocess, sys
result = subprocess.run([sys.executable,"-I","-c","import sys; sys.stderr.write('diagnostic'); sys.exit(3)"], capture_output=True, text=True, timeout=20)
assert result.returncode == 3 and result.stderr == "diagnostic"
assert result.stdout == ""''',result='The child receives its explicitly supplied environment value without changing the parent. A separate child returns exit code 3 and stderr diagnostic.',reasoning='One child can emit zero stdout characters and still fail with exit code 3. Output length is therefore not a valid success predicate.',exercise='Run a child interpreter in a temporary working directory and verify its current path.',solution='Pass cwd explicitly rather than changing the parent process’s directory.',solution_code='''from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys
with TemporaryDirectory() as directory:
    result = subprocess.run([sys.executable,"-I","-c","from pathlib import Path; print(Path.cwd())"], cwd=directory, capture_output=True, text=True, timeout=20)
    assert result.returncode == 0
    assert Path(result.stdout.strip()).resolve() == Path(directory).resolve()''',quiz='Does an empty stdout stream prove successful execution? A: yes; B: no.',explanation='Inspect exit status and relevant errors; many successful programs are silent and failed programs can print plausible text.',mistakes='Do not assume changing a child’s environment changes the shell. Avoid shell=True for simple argument passing and never treat a subprocess as untrusted-code isolation.',application='Make a preprocessing command report its exit status, working directory contract and explicit configuration inputs.',limits='The examples run trusted Python commands only and do not certify operating-system permissions or isolation policies.',compare='A function call shares the process; a subprocess has a separate process context; a hardened execution service adds controls beyond either mechanism.')

add('file-systems',intro='A filesystem organizes named paths to persistent objects. Use path-aware operations, explicit encodings and temporary directories to avoid confusing location with content.',intuition='A path is an address interpreted within a filesystem; relative addresses depend on the current directory.',theory='pathlib.Path combines path components using operating-system conventions. Absolute paths include a root; relative paths require an agreed base. exists, is_file and is_dir answer different questions. A filename extension is a convention, not proof of content. read_text/write_text need an explicit encoding for portable text, while binary methods preserve bytes. resolve normalizes paths and follows existing symlinks; simple string-prefix checks are inadequate for containment because similarly named siblings can share a prefix. For trusted local teaching input, resolve and is_relative_to illustrate a containment check, but adversarial concurrent filesystem changes need stronger controls. Avoid destructive operations outside a known temporary workspace. Prefer explicit overwrite policies, preserve raw inputs and close file handles before moving or deleting files on Windows.',code='''from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as directory:
    root = Path(directory)
    folder = root/"data"; folder.mkdir()
    target = folder/"notes.txt"
    target.write_text("café", encoding="utf-8")
    assert target.is_file() and folder.is_dir()
    assert target.read_text(encoding="utf-8") == "café"
    assert target.resolve().is_relative_to(root.resolve())''',library='''from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as directory:
    root = Path(directory).resolve()
    candidate = (root/".."/"outside.txt").resolve()
    assert not candidate.is_relative_to(root)
    inside = (root/"input.csv").resolve()
    assert inside.is_relative_to(root)
    # Neither candidate is written; these are path checks only.''',result='A real UTF-8 file round-trips inside a temporary directory. A normalized parent-traversal candidate is identified as outside without creating it.',reasoning='The path root/data/notes.txt is contained by root, but root/../outside.txt resolves to a sibling location. Counting textual prefix characters cannot establish containment.',exercise='List only regular CSV files directly inside a known folder.',solution='Combine a filename pattern with an is_file check and deterministic ordering.',solution_code='''from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as directory:
    root = Path(directory)
    (root/"a.csv").write_text("x",encoding="utf-8")
    (root/"b.txt").write_text("x",encoding="utf-8")
    (root/"folder.csv").mkdir()
    names = sorted(p.name for p in root.glob("*.csv") if p.is_file())
    assert names == ["a.csv"]''',quiz='Does a .csv suffix guarantee a regular CSV file? A: yes; B: no.',explanation='A suffix is a name convention; the path can be a directory or contain different bytes.',mistakes='Do not concatenate platform separators manually, assume a working directory or overwrite raw data without an explicit policy.',application='Design a local raw/processed artifact layout with deterministic file discovery and a documented base directory.',limits='The containment illustration is not a complete hostile-filesystem security boundary. Permissions, symlinks and concurrent changes need additional deployment controls.',compare='Text APIs decode bytes with an encoding; binary APIs preserve exact bytes. Relative paths are portable only when the base-directory contract is explicit.')

add('terminal-and-command-line',intro='A terminal hosts a shell or command-line program. Learn arguments, working directories, quoting and exit codes so scripts can be run reproducibly outside notebooks.',intuition='The shell interprets your command text, then launches a program with an argument list. Python can launch the same program directly with that list.',theory='A terminal window and a shell are different layers. PowerShell and POSIX shells use different commands and quoting rules: Get-Location versus pwd, Get-ChildItem versus ls, and different activation syntax. Python scripts receive arguments through sys.argv or a parser. Separate positional inputs from options and provide useful help/error messages. An argument containing spaces should remain one argument; do not solve this by concatenating untrusted shell text. In Python subprocess.run, a list with shell=False passes arguments directly and avoids shell metacharacter interpretation. Capture exit status and distinguish stdout results from stderr diagnostics. Environment activation affects command resolution, but calling a full interpreter path is often more reproducible. Never paste destructive commands without understanding their targets; this lesson operates only in memory or temporary directories.',code='''import subprocess, sys
code = "import sys; assert sys.argv[1:] == ['a file.csv', '--limit', '3']"
result = subprocess.run([sys.executable,"-I","-c",code,"a file.csv","--limit","3"], capture_output=True, text=True, timeout=20)
assert result.returncode == 0 and result.stdout == ""''',library='''import argparse
parser = argparse.ArgumentParser(description="Summarize a local dataset")
parser.add_argument("path")
parser.add_argument("--limit", type=int, default=10)
options = parser.parse_args(["a file.csv","--limit","3"])
assert options.path == "a file.csv" and options.limit == 3
assert "--limit" in parser.format_help()''',result='The spaced filename remains one argument and the parser converts limit to integer 3. No external file is read or shell command injected.',reasoning='The argument list has one path argument and two option tokens. Spaces inside the path string do not increase the number of arguments when passed directly as a list.',exercise='Reject a nonpositive row limit after parsing it.',solution='Parsing establishes integer syntax; a separate range check establishes the allowed domain.',solution_code='''import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--limit", type=int, default=10)
def limit(arguments):
    value = parser.parse_args(arguments).limit
    if value <= 0: raise ValueError("positive limit required")
    return value
assert limit(["--limit","2"]) == 2
try: limit(["--limit","0"])
except ValueError: pass
else: raise AssertionError("invalid limit accepted")''',quiz='Does passing a list to subprocess require shell=True to preserve a filename with spaces? A: yes; B: no.',explanation='Direct argument passing preserves the list element as one argument without shell re-parsing.',mistakes='Do not mix PowerShell and POSIX instructions blindly, interpolate external text into shell code or ignore nonzero return codes.',application='Package a dataset summarizer as a command with explicit inputs, a help message and validation errors.',limits='The examples validate argument parsing and trusted local subprocess behavior, not every shell’s interactive syntax.',compare='A notebook cell is convenient for exploration; a command-line script makes inputs and execution order explicit for repeatable jobs.')

add('vs-code',intro='A code editor helps you navigate source, select an interpreter and debug a saved program. Configure VS Code around the project’s actual environment rather than assuming its terminal and notebook use the same Python.',intuition='The editor is a control panel around files and tools; the selected interpreter is the engine that actually runs Python.',theory='Open the project folder so relative paths, settings and source control refer to the intended workspace. Install the official Python extension where appropriate, then use the command palette’s interpreter-selection action to choose the project environment. Confirm the choice from a running script using sys.executable; the status bar alone is weaker evidence than execution. Save a small .py file and run it in the selected interpreter, then add a breakpoint and inspect a local value. Notebook kernels are selected separately and should be checked with the same identity probe. Workspace settings may be stored under .vscode, but do not commit machine-specific interpreter paths or credentials. Review extension trust and workspace trust before running unfamiliar repositories. Editor type warnings and syntax colors are assistance, not proof that examples or tests pass.',code='''import sys
from pathlib import Path
interpreter = Path(sys.executable)
assert interpreter.is_file()
def summarize(values): return sum(values)/len(values)
values = [2,4,6]
result = summarize(values)  # set a breakpoint here in a saved script
assert result == 4''',library='''import json
settings = {"editor.formatOnSave":True, "files.encoding":"utf8"}
serialized = json.dumps(settings)
assert json.loads(serialized)["editor.formatOnSave"] is True
assert "python.defaultInterpreterPath" not in settings''',result='The execution probe identifies a real interpreter and computes 4. The settings example contains portable editor preferences rather than a user-specific environment path.',reasoning='Three values total 12 and average 4. At a breakpoint immediately before the assertion, inspect values and result to connect source execution with debugger state.',exercise='Create a tiny pure function whose result can be inspected at a breakpoint and checked without the editor.',solution='Keep the calculation independent of editor APIs so a terminal or test runner can execute it too.',solution_code='''def span(values):
    if not values: raise ValueError("empty input")
    return max(values)-min(values)
assert span([2,7,4]) == 5
assert span([3]) == 0''',quiz='Does selecting a terminal interpreter guarantee that every existing notebook kernel uses it? A: yes; B: no.',explanation='Notebook kernel selection is a separate execution choice and must be verified.',mistakes='Do not commit absolute user paths, confuse highlighting with validation or assume stale editor output reflects the current saved source.',application='Document a short editor setup checklist and verify the same script in both the editor and terminal.',limits='The Python blocks are executed checks; GUI steps are learner activities and do not claim automated editor testing in this session.',compare='VS Code supplies navigation/debugging integration; any editor plus a verified interpreter can run the same portable Python source.',reference=[('VS Code Python environments','https://code.visualstudio.com/docs/python/environments')])

if __name__=='__main__':write(units)
