from records import lesson,write
units=[]
def add(name,reference,**kw):units.append(lesson('development-'+name,reference=reference,**kw))

add('python-installation',[('Python setup and usage','https://docs.python.org/3.12/using/index.html')],intro='A usable Python installation is a verified interpreter plus the packages and permissions needed for a project. Install from a trusted distribution and verify the actual executable before adding tools.',intuition='The command named python is a route to an interpreter, not a guarantee that it is the interpreter you intended.',theory='Choose a supported Python 3 version and trusted installer appropriate to the operating system. On Windows, the Python launcher may select versions differently from a PATH-resolved python command; on macOS/Linux, python3 may be the relevant command. Avoid replacing an operating system’s managed interpreter. After installation, run a version check and a small script, then inspect sys.executable from that process. Use the same interpreter with -m pip so installation targets that environment. A successful installer screen does not establish that an editor, terminal and notebook select the same executable. Create a project environment rather than installing unrelated dependencies globally. If command resolution fails, inspect shell PATH and launcher configuration before reinstalling everything. No admin privileges should be needed merely to run a project’s already installed interpreter.',code='''import sys
from pathlib import Path
assert sys.version_info >= (3,12)
assert Path(sys.executable).is_file()
assert isinstance(sys.version, str)
assert 2+3 == 5''',library='''import subprocess, sys
result = subprocess.run([sys.executable,"--version"],capture_output=True,text=True,timeout=20)
assert result.returncode == 0
assert (result.stdout+result.stderr).startswith("Python 3.")''',result='The current trusted interpreter is a real executable, reports Python 3 and executes a known calculation. These probes verify execution, not every installer option.',reasoning='Two interpreter paths can report the same major/minor version but have different packages. Version equality is therefore necessary for some compatibility checks but insufficient for environment identity.',exercise='Verify that a child started with the current executable uses that same executable.',solution='Pass sys.executable explicitly and inspect the child’s reported path.',solution_code='''import subprocess, sys
from pathlib import Path
result = subprocess.run([sys.executable,"-I","-c","import sys; print(sys.executable)"],capture_output=True,text=True,timeout=20)
assert result.returncode == 0
assert Path(result.stdout.strip()).resolve() == Path(sys.executable).resolve()''',quiz='Does running a bare pip command guarantee installation into the Python currently used by a notebook? A: yes; B: no.',explanation='Command resolution and kernel selection can differ; use the intended interpreter and verify the kernel.',mistakes='Avoid untrusted installers, modifying system Python or assuming identical versions imply identical package environments.',application='Prepare an installation verification note with interpreter path, version and a successful saved-script run.',limits='Installer GUI steps differ by operating system and are learner activities. The executed examples verify the current environment only.',compare='A system interpreter supports OS tools; a project environment isolates dependencies; a notebook kernel selects a concrete execution process.')

add('jupyter',[('Jupyter notebook documentation','https://jupyter-notebook.readthedocs.io/en/stable/notebook.html')],intro='A notebook combines source cells, narrative and outputs around a running kernel. Make its result reproducible by controlling execution order and separating saved source from live variable state.',intuition='The notebook document is a lab journal; the kernel is the active process doing the work. Saving one does not freeze the other.',theory='Code cells run in a kernel namespace that persists across executions. Re-running a cell can mutate prior state, and visual cell order is not necessarily execution order. Markdown cells explain assumptions and results but do not create Python variables. Restarting a kernel clears runtime variables; reopening a saved notebook may still show old outputs that were not regenerated. Use a clean restart followed by Run All to check top-to-bottom reproducibility. Keep imports and configuration near the beginning, avoid hidden dependencies on previously deleted cells, and move reusable logic into functions or modules. A notebook is structured JSON with cells and metadata; exporting source does not preserve every rich artifact or environment dependency. Review notebooks before sharing because outputs may contain paths, private rows or credentials. Kernel selection should be verified with sys.executable.',code='''namespace = {}
cell1 = "values = [2,4,6]"
cell2 = "result = sum(values)/len(values)"
exec(cell1, namespace); exec(cell2, namespace)
assert namespace["result"] == 4
fresh = {}
try: exec(cell2, fresh)
except NameError: pass
else: raise AssertionError("hidden dependency not exposed")''',library='''import json
notebook = {"nbformat":4,"nbformat_minor":5,"metadata":{},"cells":[
    {"cell_type":"markdown","metadata":{},"source":["# Experiment"]},
    {"cell_type":"code","metadata":{},"source":["value = 2 + 3"],"outputs":[],"execution_count":None}]}
decoded = json.loads(json.dumps(notebook))
assert decoded["cells"][1]["execution_count"] is None
assert decoded["cells"][1]["outputs"] == []''',result='The two trusted code strings produce 4 when run in order; the second alone fails after a simulated reset. The JSON example stores source without claiming that a Jupyter kernel executed it.',reasoning='Running an increment cell twice changes state twice even if only one cell is visible. Execution count is a historical marker, not proof that saved outputs match current inputs.',exercise='Make a calculation independent of stale notebook variables.',solution='Move the logic into a pure function with explicit arguments and check it from a clean namespace.',solution_code='''def mean(values):
    if not values: raise ValueError("empty values")
    return sum(values)/len(values)
assert mean([2,4,6]) == 4
assert mean([1,2]) == 1.5''',quiz='Does reopening a notebook prove that its visible outputs were recomputed in the new session? A: yes; B: no.',explanation='Saved outputs can be stale. Restart and run all source in order to regenerate evidence.',mistakes='Do not rely on deleted cells, confuse Markdown with executable code or share sensitive output blindly. The exec calls here use repository-authored fixed strings only.',application='Build a short notebook that restarts and runs cleanly, with explicit inputs and a final assertion cell.',limits='The Python examples illustrate state and document structure; they do not launch or certify a live Jupyter GUI/kernel session.',compare='Notebooks favor iterative explanation; scripts favor explicit sequential execution; modules favor reusable tested logic. Combine them deliberately.')

add('google-colab',[('Colab FAQ','https://research.google.com/colaboratory/faq.html')],intro='Colab offers hosted notebook runtimes, but the notebook document, runtime filesystem and externally stored data have different lifetimes. Learn to make a session reproducible without assuming permanent compute.',intuition='A hosted runtime is a temporary workspace; durable inputs and notebook source need an explicit storage plan.',theory='Open a notebook, inspect its selected runtime and verify Python/package versions from a cell before relying on an example. Runtime resources, session limits and available accelerators vary; choosing a hardware option does not guarantee that a library uses it or that a session will remain available. Uploaded files in a runtime should be treated as temporary unless the service’s current storage contract says otherwise. Save the notebook and export required artifacts intentionally. Mounting external storage or accessing private data requires an authorized account workflow and should never be simulated with invented credentials. Keep secrets out of notebook source and outputs. Record package installation steps, source data locations and seeds, but do not assume that one seed or yesterday’s runtime image guarantees identical future results. Restart and run all to expose hidden state, just as in a local notebook.',code='''import sys, platform
assert sys.version_info.major == 3
environment = {"python":platform.python_version(),"platform":platform.system()}
assert environment["python"] and environment["platform"]
# This portable probe is valid locally too; it does not claim Colab access.''',library='''from tempfile import TemporaryDirectory
from pathlib import Path
with TemporaryDirectory() as directory:
    temporary = Path(directory)/"result.txt"
    temporary.write_text("score=0.5",encoding="utf-8")
    assert temporary.read_text(encoding="utf-8") == "score=0.5"
assert not temporary.exists()''',result='The environment probe records real local values, while the temporary-file example demonstrates a lifetime boundary. Neither block claims that a hosted Colab session was opened.',reasoning='A saved notebook and one temporary result file are two artifacts with different persistence contracts. Saving the first does not logically guarantee retention of the second.',exercise='Keep a small reproducibility manifest with package and input metadata, excluding secrets.',solution='Serialize only declared nonsecret fields and validate its structure.',solution_code='''import json, sys
manifest = {"python":list(sys.version_info[:3]),"dataset":"synthetic fixture","seed":42}
restored = json.loads(json.dumps(manifest))
assert restored["seed"] == 42
assert "token" not in restored and "password" not in restored''',quiz='Does selecting a GPU runtime prove that a NumPy expression executed on a GPU? A: yes; B: no.',explanation='A device being available and a library using that device are separate facts.',mistakes='Do not promise unlimited sessions, commit tokens, assume mounted storage or confuse a runtime file with a durable dataset copy.',application='Create a portable notebook checklist covering environment, authorized data access, restart/run-all and artifact export.',limits='Hosted availability and limits can change. These examples are portable Python checks; account sign-in, mounts and accelerator execution remain explicit learner activities.',compare='Hosted notebooks reduce local setup but introduce runtime availability and data-governance considerations; local environments offer different control and resource constraints.')

add('git-and-github',[('Pro Git book','https://git-scm.com/book/en/v2')],intro='Git records local history; GitHub hosts collaboration around Git repositories. Learn the working tree, staging area and commits before treating push as a save button.',intuition='The working tree is current editing, the index is the proposed snapshot, and a commit records that staged snapshot in history.',theory='git status distinguishes tracked modifications, staged changes and untracked files. git add updates the index; commit records its snapshot with metadata and a parent relationship. A branch is a movable name for a history tip, not a second physical copy of every file. A remote is a configured repository location; fetch updates remote-tracking information, while merge/rebase integrate history through different operations. Push changes a remote and requires explicit authority in collaborative work. Review diffs before committing and never commit credentials, private data or large generated artifacts just because they appeared in the working folder. .gitignore prevents ordinary addition of matching untracked files, not removal of secrets already committed. The examples create isolated temporary repositories and local commits only; they never contact GitHub or modify the learner’s real repository.',code='''from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
with TemporaryDirectory() as directory:
    def git(*arguments):
        return subprocess.run(["git",*arguments],cwd=directory,capture_output=True,text=True,check=True,timeout=20)
    git("-c","init.defaultBranch=main","init")
    git("config","user.name","Teaching User")
    git("config","user.email","learner@example.invalid")
    Path(directory,"notes.txt").write_text("first version",encoding="utf-8")
    git("add","notes.txt")
    git("-c","commit.gpgsign=false","commit","-m","Add teaching note")
    assert git("status","--porcelain").stdout == ""
    assert git("show","HEAD:notes.txt").stdout == "first version"''',library='''from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
with TemporaryDirectory() as directory:
    subprocess.run(["git","init",directory],capture_output=True,check=True,timeout=20)
    Path(directory,".gitignore").write_text("private.env\\n",encoding="utf-8")
    Path(directory,"private.env").write_text("synthetic=true",encoding="utf-8")
    result = subprocess.run(["git","check-ignore","private.env"],cwd=directory,capture_output=True,text=True,check=True,timeout=20)
    assert result.stdout.strip() == "private.env"''',result='A real temporary local commit stores first version and leaves its working tree clean. A separate repository ignores a synthetic private.env path; no remote or push is configured.',reasoning='Editing a tracked file after staging does not update the already staged snapshot. A commit can therefore contain one version while the working tree contains a later version.',exercise='Inspect a proposed change without modifying history or a remote.',solution='Use a local diff before staging and confirm the changed line appears.',solution_code='''from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
with TemporaryDirectory() as directory:
    subprocess.run(["git","init",directory],capture_output=True,check=True,timeout=20)
    path = Path(directory,"notes.txt"); path.write_text("old",encoding="utf-8")
    subprocess.run(["git","add","notes.txt"],cwd=directory,check=True,timeout=20)
    path.write_text("new",encoding="utf-8")
    result = subprocess.run(["git","diff","--","notes.txt"],cwd=directory,capture_output=True,text=True,check=True,timeout=20)
    assert "-old" in result.stdout and "+new" in result.stdout''',quiz='Does committing locally automatically publish changes to GitHub? A: yes; B: no.',explanation='A local commit updates local history. Publishing to a remote is a separate authorized operation.',mistakes='Do not commit secrets, confuse fetch with merge or use destructive history commands without understanding shared work. Review both staged and unstaged diffs.',application='Maintain a small analysis repository with source, environment notes and synthetic fixtures while excluding generated/private artifacts.',limits='Examples require an installed Git executable and validate local operations only. Hosted authentication, pull requests and remote permissions are not exercised.',compare='Git provides versioned history; GitHub provides hosting and collaboration features. File backups serve another purpose and do not replace either review or access control.')

add('virtual-environments',[('Python venv','https://docs.python.org/3.12/library/venv.html')],intro='A virtual environment gives a project its own Python package location and interpreter entry point. It prevents many dependency collisions but is not a container or security sandbox.',intuition='Each project gets a separate toolbox while still using a compatible underlying Python installation.',theory='python -m venv .venv creates an environment; normal creation includes pip unless configured otherwise. Activation adjusts shell PATH and prompts so commands resolve to the environment, but activation is optional when you call its interpreter directly. On Windows the executable is normally .venv/Scripts/python.exe; on POSIX systems it is .venv/bin/python. sys.prefix identifies the active environment, while sys.base_prefix points to the underlying installation. Environments can still access the filesystem, network and credentials available to their process. Do not commit the environment directory: recreate it from declared requirements and version metadata. Moving an environment between machines is unreliable because interpreter paths and installed binaries can be platform-specific. A notebook kernel must explicitly use the environment; activating a terminal does not retarget an already running kernel.',code='''import venv, subprocess, os
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as directory:
    environment = Path(directory)/"env"
    venv.EnvBuilder(with_pip=False).create(environment)
    executable = environment/("Scripts/python.exe" if os.name=="nt" else "bin/python")
    result = subprocess.run([str(executable),"-I","-c","import sys; assert sys.prefix != sys.base_prefix"],capture_output=True,text=True,timeout=30)
    assert executable.is_file() and result.returncode == 0''',library='''import sys
from pathlib import Path
identity = {"executable":str(Path(sys.executable).resolve()),"prefix":sys.prefix,"base_prefix":sys.base_prefix}
assert identity["executable"] and Path(identity["prefix"]).exists()
# Whether this process is in a venv is observed, not assumed.
in_environment = sys.prefix != sys.base_prefix
assert isinstance(in_environment, bool)''',result='The first block creates and executes a real isolated package-location environment in a temporary directory. It skips pip installation only to keep this offline check minimal.',reasoning='Two environments can share one base interpreter while having different prefixes and package sets. Separate package locations do not imply separate operating-system users or permissions.',exercise='Construct the platform-appropriate environment interpreter path without activating a shell.',solution='Select Scripts/python.exe on Windows and bin/python on POSIX, then use that path as a subprocess argument.',solution_code='''from pathlib import Path
def interpreter(root, windows):
    return Path(root)/("Scripts/python.exe" if windows else "bin/python")
assert interpreter("project-env",True).parts[-2:] == ("Scripts","python.exe")
assert interpreter("project-env",False).parts[-2:] == ("bin","python")''',quiz='Is an activated venv a security boundary for hostile Python code? A: yes; B: no.',explanation='It changes package/import context and command resolution, not the process’s operating-system authority.',mistakes='Do not commit .venv, install through an unrelated pip, assume activation is mandatory or treat virtual environments as hostile-code isolation.',application='Create a project environment, verify its interpreter and record reproducible dependency installation instructions.',limits='The execution check creates an environment without pip and does not install arbitrary packages. Native dependencies and platform differences still matter.',compare='venv isolates Python packages; containers package broader runtime dependencies; hardened sandboxes add explicit security controls.')

add('package-management',[('Python packaging guide','https://packaging.python.org/en/latest/tutorials/installing-packages/')],intro='Package management connects declared dependencies to an actual interpreter environment. Learn distribution names, import names, version constraints and reproducibility without installing unknown packages blindly.',intuition='A requirements file is a recipe for dependencies; the installed environment is the meal that must be inspected and tested.',theory='Use python -m pip with the intended interpreter to avoid sending an installation to a different environment. A distribution name such as scikit-learn can differ from its Python import name sklearn. Version constraints express acceptable ranges, while exact pins record particular versions; neither alone guarantees reproducibility across operating systems or native-library builds. Dependency resolution includes transitive requirements, so record the resolved environment when results matter. pip freeze lists installed distributions but may include unrelated packages from a broad environment; start with a project-specific one. pip check detects declared dependency conflicts, not every runtime incompatibility or security issue. Install from trusted indexes, review package identity and avoid entering credentials into committed index URLs. Optional engines such as openpyxl or pyarrow must be documented when a lesson uses Excel or Parquet. Re-run meaningful examples after changing dependencies rather than trusting a successful installer exit.',code='''from importlib.metadata import version, packages_distributions
numpy_version = version("numpy")
assert isinstance(numpy_version,str) and numpy_version
mapping = packages_distributions()
assert "numpy" in mapping
assert any(name.lower()=="numpy" for name in mapping["numpy"])''',library='''from packaging.requirements import Requirement
from packaging.version import Version
requirement = Requirement("numpy>=2.0,<3")
assert Version("2.5.5") in requirement.specifier
assert Version("3.0.0") not in requirement.specifier
assert requirement.name == "numpy"''',result='Installed NumPy metadata is inspected without reinstalling it. The parsed range accepts illustrative 2.5.5 and excludes 3.0.0; this is a constraint check, not a compatibility guarantee.',reasoning='A lower bound of 2.0 and exclusive upper bound 3 permits multiple versions. Two machines can satisfy the same range yet run different resolved versions.',exercise='Record distribution versions for the packages a small report actually imports.',solution='Use importlib.metadata and keep the mapping as nonsecret environment metadata.',solution_code='''from importlib.metadata import version
import json
record = {name:version(name) for name in ["numpy","pandas"]}
assert all(isinstance(value,str) and value for value in record.values())
assert json.loads(json.dumps(record)) == record''',quiz='Does successful installation prove that every scientific calculation still produces an appropriate result? A: yes; B: no.',explanation='Installation and behavioral validation are different checks. Re-run tested examples and inspect relevant changes.',mistakes='Do not confuse import names with distribution names, claim ranges are a lockfile or install into a shared global environment casually.',application='Prepare an environment note with direct dependencies, resolved versions and a known-result smoke check.',limits='These examples inspect metadata and parse constraints; they do not contact package indexes. Supply-chain trust and binary compatibility require separate review.',compare='Version ranges express policy, exact environment snapshots record observations, and tested lockfiles can improve repeatability within their platform/tooling scope.')

if __name__=='__main__':write(units)
