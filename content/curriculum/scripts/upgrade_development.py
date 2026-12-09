"""Twelve inspected development lessons with concrete process/resource/state traces."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'development-computer-fundamentals':profile(
 'A saved program is a set of instructions; a process is an execution of them. Data in memory and bytes on disk have different lifetimes and representations.',
 'Text characters are represented through an encoding before bytes are stored/transmitted. Python len on text counts code points, not bytes or every displayed grapheme. Encoding/decoding is a deliberate reversible contract when the same representation is used correctly.',
 'café contains four code points but five UTF-8 bytes because é requires two bytes. Encoding then decoding with UTF-8 recovers exactly the original text. Eight binary bits offer 256 possible patterns; that does not imply every character occupies one byte.',
 'Round-trip data followed by a right arrow and model. Hint 1: encode explicitly as UTF-8. Hint 2: decode with that same encoding. Worked solution: text returns unchanged while the intermediate payload is bytes. Do not compare byte count with displayed-character count as though they were the same unit.',
 'A Python name binding is not a disk save. Printing a result does not persist all program state. A program that displays no text can still succeed or fail through its exit status.',
 'Why is len("café".encode("utf-8")) five while text length is four?',['One code point uses two bytes in this encoding.','Python secretly adds a fifth letter.','Every Unicode character uses exactly one byte.'],0,'The code-point and byte representations count different units.'),
'development-cpu-ram-storage-and-gpu':profile(
 'CPU/GPU perform computation, RAM holds active working data and storage preserves files. Choosing an accelerator does not remove data movement or memory limits.',
 'Raw array bytes equal element count times dtype width. A real training job also holds gradients, optimizer state, activations and temporary buffers. GPU availability, framework support and actual kernel execution are separate checks. The NumPy examples here are CPU calculations, not performance benchmarks.',
 'A thousand-by-twenty float64 matrix has twenty thousand elements at eight bytes: 160000 data bytes. Float32 halves that to 80000. Keeping two float64 temporaries as well as the original raises raw data storage to 480000 bytes before overhead.',
 'Estimate a hundred-thousand-by-fifty float32 matrix before allocation. Hint 1: five million entries. Hint 2: four bytes per entry. Worked solution: twenty million decimal bytes, about 19.07 MiB. State bytes/MB/MiB explicitly and reserve extra memory for actual operations.',
 'Installing a library does not prove GPU use. Array nbytes excludes Python/process overhead and temporary arrays. Smaller dtype changes precision/range as well as memory.',
 'Why does changing float64 to float32 halve this array’s raw storage?',['The entry count stays fixed and bytes per entry drop from eight to four.','The matrix loses half its rows.','The GPU compresses it automatically.'],0,'Memory arithmetic follows shape and representation; hardware use is a separate question.'),
'development-operating-system-basics':profile(
 'An operating system gives a running process resources and context: working directory, inherited environment, permissions and exit status. Those are not identical to the program’s printed output.',
 'The example copies environment mappings before changing the child’s version. Explicit executable paths and argument arrays avoid ambiguous shell resolution. capture_output separates stdout/stderr, while returncode records the process result. A child process alone is not a hardened sandbox.',
 'The first child sees LESSON_FLAG and returns zero with empty stdout; the parent’s environment mapping was not mutated. The second writes diagnostic to stderr, emits no stdout and exits three. Empty output therefore does not imply success.',
 'Run a child with cwd pointing to a temporary practice directory. Hint 1: pass cwd to subprocess rather than calling os.chdir globally. Hint 2: compare resolved paths. Worked solution: the child prints that directory, the parent keeps its own working directory, and the process return code is checked separately.',
 'Printed “success” cannot override a nonzero exit code under a command’s contract. Environment changes do not flow automatically from child to parent. Use bounded timeouts and avoid dumping secret-bearing environments.',
 'What indicates the second child’s failure in the fixture?',['Return code three, independently of empty stdout.','Only the number of printed characters.','The Python file extension.'],0,'The program deliberately exits nonzero; stdout and stderr serve different communication roles.'),
'development-file-systems':profile(
 'A path names a location under a base; it is not the file’s content. Resolve the intended base before reasoning about relative names or containment.',
 'Path objects combine components portably. is_file/is_dir distinguish kinds. Text methods decode/encode; byte methods preserve exact representations. Resolve plus is_relative_to is a useful trusted teaching check but does not solve all adversarial filesystem race cases.',
 'The temporary root contains data/notes.txt with explicit UTF-8 content café. Resolving root/../outside.txt reaches a sibling, failing containment. Listing *.csv alone can include a directory named folder.csv, so the exercise also tests is_file and sorts names.',
 'Create a.csv,b.txt and folder.csv in a temporary practice root. Hint 1: glob matches names. Hint 2: filter to regular files. Worked solution: sorted CSV file names contains only a.csv. Neither a matching extension nor a string prefix proves content type or safe containment.',
 'Do not use destructive operations to demonstrate path checks. Preserve raw files and explicit overwrite policies. Relative paths resolve from process cwd, which need not equal the script’s folder.',
 'Why does folder.csv not belong in the CSV file listing?',['It is a directory despite its matching suffix.','CSV cannot have a period in its name.','Sorted removes all directories automatically.'],0,'Pattern matching and file-kind validation are distinct operations.'),
'development-terminal-and-command-line':profile(
 'The terminal displays a session; the shell interprets command syntax. A Python process can receive a direct argument list without asking a shell to parse another string.',
 'Argument boundaries matter, especially for paths with spaces. argparse converts declared syntax, then domain checks validate allowed ranges. PowerShell and POSIX quoting/activation differ; a full interpreter path can make invocation identity explicit.',
 'The direct child receives exactly three user arguments: a file.csv as one string, --limit,3. argparse maps path to that spaced string and limit to integer three. A parsed integer zero is syntactically valid but rejected by the separate positive-domain rule.',
 'Predict arguments when the path contains spaces. Hint 1: keep the path as one list element. Hint 2: do not concatenate shell text. Worked solution: direct subprocess argument arrays preserve a file.csv intact. Then --limit 0 reaches the range check and raises the declared ValueError.',
 'Parsing int is not validation of positivity. Avoid shell=True and interpolated untrusted text for ordinary process arguments. Inspect targets before filesystem mutations; these examples use only memory/temporary directories.',
 'Why does a file.csv remain one argument in this fixture?',['It is passed as one element in a direct argument list.','Every shell ignores spaces automatically.','argparse deletes spaces from filenames.'],0,'No shell splitting is applied to that list element.'),
'development-vs-code':profile(
 'An editor helps navigate and inspect code; the selected interpreter actually executes it. Verify that connection with a running program rather than relying only on a status label.',
 'Open the intended project folder, select its interpreter and save a small script. Notebook kernels have their own selection. A breakpoint pauses execution before its line; the result of a function call on that line becomes available only after stepping over or into the call.',
 'Values [2,4,6] total twelve and average four. At the breakpoint on result=summarize(values), values exists but result has not yet been assigned on a fresh run. Step over the call to inspect result four. The original generic breakpoint description is clarified in this retained source.',
 'Inspect span([2,7,4]) in the debugger and terminal. Hint 1: max is seven,min two. Hint 2: the pure function has no editor-specific dependency. Worked solution: both paths return five; a singleton returns zero and empty input raises. Record sys.executable to confirm which environment ran it.',
 'Syntax colors and type hints are assistance, not executed tests. Do not commit a machine-specific interpreter path. A selected terminal environment does not retarget an already-running notebook kernel.',
 'At a breakpoint on a fresh result=summarize(values) line, when is result available?',['After the assignment executes, for example by stepping over the call.','Always before that line executes.','Only after editing the status bar.'],0,'The debugger stops before executing the highlighted statement; local state follows execution order.'),
'development-python-installation':profile(
 'An installed Python and a command named python are not necessarily the same interpreter you intended. Environment identity must be observed from the running process.',
 'Version checks establish a compatibility dimension; executable path identifies the actual selected process. Editors, launchers, terminal PATH and notebook kernels can choose differently. Use the intended interpreter’s -m pip and avoid replacing an OS-managed installation.',
 'The portable fixture checks Python at least 3.12 for this curriculum, an actual executable file and arithmetic two plus three=five. Two distinct environments can both report that version but contain different packages. A child started with sys.executable should report that same resolved executable.',
 'Compare the terminal and notebook sys.executable values. Hint 1: inspect from each running process. Hint 2: matching version text alone is insufficient. Worked solution: if paths differ, select the intended kernel/interpreter and rerun the probe before installing missing dependencies. Do not reinstall everything without diagnosing command resolution.',
 'An installer completion screen does not establish editor/kernel selection. Use trusted installation sources and a project environment. These probes do not perform an installation or claim browser UI steps were tested.',
 'Why can equal Python versions still produce different import behavior?',['Different environments can have different installed distributions.','The version number uniquely identifies all package files.','Every interpreter automatically shares packages.'],0,'Version and environment identity are related but distinct facts.'),
'development-jupyter':profile(
 'A notebook’s visible order and its runtime history can diverge. The kernel remembers previous execution, including variables no longer obvious in the saved cell sequence.',
 'Code runs in a persistent namespace, while markdown explains without creating Python values. Restart clears runtime state but saved outputs may remain visible. A clean Run All checks top-to-bottom dependencies. The exec calls here execute fixed trusted teaching strings to model namespaces, never learner-supplied input.',
 'Executing values=[2,4,6] then the mean cell stores result four. Executing only the mean cell in a new empty namespace raises NameError because values does not exist. The notebook JSON fixture contains no outputs and execution_count None, not a completed computation.',
 'Move the mean calculation into an explicit-argument function. Hint 1: no hidden global values variable. Hint 2: reject empty input before division. Worked solution: mean([1,2]) gives 1.5 in a clean process and mean([2,4,6]) gives four independently of prior cells. Restart and run the whole real notebook to confirm its dependencies.',
 'A visible saved output is not proof it matches the current input. Repeated mutation can accumulate state. Never execute arbitrary external text with exec merely because the trusted namespace demonstration uses it.',
 'Why does the second cell fail in the fresh namespace?',['Its required values binding was created only by the first cell.','Jupyter cannot compute averages.','Markdown automatically deleted the result.'],0,'The missing dependency is exposed when previous kernel state is removed.'),
'development-google-colab':profile(
 'A hosted notebook gives you a runtime with a lifecycle separate from the saved notebook document. Treat temporary runtime files and persistent artifacts deliberately.',
 'Verify interpreter/packages in the selected runtime. Hardware options and availability vary; choosing a GPU option is not proof of GPU execution. Save/export needed artifacts under the actual service/storage contract and keep credentials out of cells/outputs. Local probes demonstrate portable mechanics, not Colab access.',
 'The environment dictionary records observed version/platform strings. The temporary-file fixture exists and contains score=0.5 inside its context, then disappears on cleanup. That local lifetime model illustrates why saving a notebook and preserving a result file are different tasks; it is not a measurement of Colab retention.',
 'Create a nonsecret reproducibility record. Hint 1: include declared input identity, version metadata and seed. Hint 2: omit token/password fields and private rows. Worked solution: serialize the synthetic manifest and verify its structure; separately test saving needed outputs in the actual authorized environment before relying on persistence.',
 'Do not invent a mounted drive, authenticated account or accelerator. A seed does not freeze provider images or all numeric behavior. Browser/runtime interactions remain pending verification in this content branch.',
 'Does saving a notebook logically prove its temporary result file will survive runtime replacement?',['No; they have separate persistence contracts.','Yes; every temporary path is copied automatically.','Only if the file ends in txt.'],0,'Explicit artifact retention/export needs its own check under the chosen storage workflow.'),
'development-git-and-github':profile(
 'Git separates a mutable working file, a staged snapshot and committed history. GitHub adds hosting/review; local version control does not require contacting it.',
 'The demonstrations create isolated temporary repositories, configure synthetic local identity and record a local commit. git add updates the index; commit records that state. A later working edit remains unstaged until added. Ignore patterns affect ordinary untracked additions, not already committed secrets.',
 'Writing first version, staging and committing produces a clean temporary tree whose HEAD file contains first version. In the independent diff fixture, old is staged then new is written; git diff shows -old,+new because it compares working file with index. No remote is used.',
 'Inspect both boundaries before a proposed commit. Hint 1: run ordinary diff for unstaged changes. Hint 2: use diff --cached for the staged snapshot. Worked solution: review exactly what will enter history, then decide whether to stage the later edit. Pushing is a separate remote mutation requiring authority; none is performed by these examples.',
 'A branch name is not a copied directory. gitignore does not erase committed credentials. Do not run teaching mutations in the learner’s valuable repository; the executable blocks own their temporary roots.',
 'What version would a normal commit contain after old was staged and new was written without another add?',['The staged old version.','Every untracked file automatically.','Only the latest remote version.'],0,'The index is the proposed snapshot; working-file changes do not retroactively alter it.'),
'development-virtual-environments':profile(
 'A virtual environment selects Python package context for a project. It does not create a separate operating-system security boundary.',
 'Activation adjusts shell command resolution but direct interpreter invocation is sufficient. sys.prefix and sys.base_prefix reveal environment identity. The temporary fixture deliberately uses with_pip=False to test interpreter isolation without installation/network steps; normal CLI venv creation ordinarily includes pip.',
 'The created environment executable is Scripts/python.exe on Windows or bin/python on POSIX. Its child asserts prefix differs from base_prefix. The independent identity probe records whichever environment actually runs it instead of assuming the result. Both retain normal process filesystem/network permissions.',
 'Invoke the environment interpreter without activation. Hint 1: construct the platform path explicitly. Hint 2: pass it as the first subprocess argument. Worked solution: run the chosen path with -c to inspect prefixes, then install only through that same executable when needed. An already-running notebook kernel still needs its own selection/restart.',
 'Do not commit or relocate the whole environment as a reproducibility strategy. Package isolation is not a sandbox. A test environment without pip is intentional here and does not imply normal venv creation lacks it.',
 'Is activation required to execute the environment’s Python?',['No; its full interpreter path can be called directly.','Yes; otherwise sys.executable cannot exist.','Only GitHub can activate environments.'],0,'Activation is shell convenience; process executable selection is the underlying mechanism.'),
'development-package-management':profile(
 'Installing packages resolves distributions into an environment. Importing code uses that installed environment; the names and guarantees of those operations differ.',
 'Distribution scikit-learn imports as sklearn. Version ranges state allowed versions, while exact observations/locks record a chosen resolution under platform/tool assumptions. pip check verifies declared dependency consistency, not every runtime or security property. Document optional Excel/Parquet engines explicitly.',
 'The requirement numpy at least 2.0 but below 3 admits example 2.5.5 and excludes 3.0.0. That is a specifier-membership demonstration, not a claim that either is the learner’s installed version. metadata.version records the actual observed distribution string.',
 'Record only NumPy and Pandas versions for a small report. Hint 1: look up installed distribution metadata. Hint 2: serialize nonsecret strings. Worked solution: the dictionary round-trips through JSON; do not replace observations with tutorial version numbers. After a dependency change, rerun the report’s meaningful examples.',
 'A successful install exit does not prove the editor uses that interpreter. Freeze from a broad environment can include unrelated packages. Avoid credentials in committed package-index URLs.',
 'What does the version-range assertion establish about 2.5.5?',['It satisfies the declared example specifier.','It is definitely installed on every machine.','It guarantees all future package compatibility.'],0,'Requirement policy and observed environment identity are separate evidence.')
}

MATH={
'development-computer-fundamentals':[(r'N=2^b','N is the number of distinct patterns and b independent binary bit positions; each position offers two choices.'),(r'b=8\Longrightarrow N=2^8=256','Multiply two choices eight times for one eight-bit byte; a Unicode character can use several bytes.')],
'development-cpu-ram-storage-and-gpu':[(r'B=nrw','B is raw array bytes, n rows,r feature columns and w bytes per element.'),(r'B=1000(20)(8)=160000\ \mathrm{bytes}','Evaluate the float64 teaching matrix.'),(r'B_{\mathrm{original+two\ temporaries}}=3(160000)=480000\ \mathrm{bytes}','Count three equal-size data buffers while explicitly excluding process/library overhead.')]
}

VISUALS={
'computer-fundamentals':'saved source text -> interpreter/process -> computation in RAM\ntext --explicit encoding--> bytes --explicit decoding--> text\ncomputed result -> explicit file/output operation -> persisted artifact',
'cpu-ram-storage-and-gpu':'storage file -> RAM working array -> CPU computation\n                         -> optional device transfer -> supported GPU kernel\nresult buffers + temporaries + model state -> peak memory to measure',
'operating-system-basics':'parent executable + cwd + copied environment\n  -> child process -> stdout / stderr / return code\nchild environment changes do not mutate the parent mapping',
'file-systems':'declared root + relative components -> resolved location\n  -> containment + file-kind checks -> explicit text/byte operation\nsame filename suffix does not imply same file kind/content',
'terminal-and-command-line':'terminal -> chosen shell -> command resolution\nPython direct argument list -> child argv -> argparse syntax -> domain checks\nresult stdout + diagnostic stderr + exit status',
'vs-code':'project folder -> selected interpreter -> saved script\n  -> breakpoint BEFORE line -> step over assignment -> inspect result\nnotebook kernel selection -> independent executable identity probe',
'python-installation':'trusted installation -> launcher/PATH/editor/kernel selection\n  -> running sys.executable + version probe\n  -> project environment -> same-interpreter package tools',
'jupyter':'fresh kernel {} -> run values cell -> values binding\n                -> run mean cell -> result four\nfresh kernel {} -> mean cell alone -> NameError\nsaved output is a document artifact, not current execution proof',
'google-colab':'saved notebook document       temporary runtime process/files\n          |                               |\n          +-> explicit artifact save/export policy <-+\nverify current environment; do not assume accelerator or persistence',
'git-and-github':'working notes.txt --git add--> index snapshot --commit--> local history\n      later edit affects working file only\nremote fetch/push/review are separate authorized workflows',
'virtual-environments':'base interpreter -> venv prefix + package context\n  -> explicit environment executable -> process\nshell activation changes command lookup, not OS permissions',
'package-management':'declared version constraints -> selected resolver/environment\n  -> installed distribution metadata -> import module\n  -> dependency check + meaningful executed example'
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        if lid in MATH: activity['derivation']=MATH[lid]
        activity['visual']=VISUALS[lid.removeprefix('development-')]
        if lid=='development-vs-code':
            activity['sourceFixes']=[('At a breakpoint immediately before the assertion, inspect values and result to connect source execution with debugger state.','At the indicated breakpoint on the assignment, inspect values first; step over the call before inspecting the newly assigned result. This connects source execution order with debugger state.')]
        augment(lid,activity,stage='development-12')
