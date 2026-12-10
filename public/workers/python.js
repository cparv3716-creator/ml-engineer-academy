/* Dedicated, disposable Python runtime. Never executes in the API process. */
let runtime;
async function initializeRuntime() {
  let lastError;
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      importScripts("https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.js");
      return await loadPyodide({
        indexURL: "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/",
      });
    } catch (error) {
      lastError = error;
      if (attempt === 0)
        await new Promise((resolve) => setTimeout(resolve, 400));
    }
  }
  throw lastError;
}
self.onmessage = async ({ data: { code, stdin, isolated } }) => {
  const start = performance.now();
  let stdout = "",
    stderr = "";
  let globals;
  try {
    if (!runtime) {
      self.postMessage({ status: "loading" });
      runtime = await initializeRuntime();
    }
    runtime.setStdout({
      batched: (line) => {
        if (stdout.length < 1000000)
          stdout += (line + "\n").slice(0, 1000000 - stdout.length);
      },
    });
    runtime.setStderr({
      batched: (line) => {
        if (stderr.length < 1000000)
          stderr += (line + "\n").slice(0, 1000000 - stderr.length);
      },
    });
    const lines = stdin.split("\n");
    let index = 0;
    runtime.setStdin({
      stdin: () => (index < lines.length ? lines[index++] : null),
    });
    self.postMessage({status:'progress',message:'Resolving browser-compatible Python packages…'});
    await runtime.loadPackagesFromImports(code,{messageCallback:message=>self.postMessage({status:'progress',message})});
    if (/matplotlib/.test(code))
      await runtime.runPythonAsync(
        'import matplotlib\nmatplotlib.use("Agg")\n',
      );
    if(isolated)globals=runtime.runPython("dict(__name__='__main__')");
    self.postMessage({status:'progress',message:'Executing Python…'});
    const value = await runtime.runPythonAsync(code,globals?{globals}:undefined);
    const artifacts = [];
    if (
      value &&
      typeof value.to_json === "function" &&
      typeof value.columns !== "undefined"
    ) {
      const preview = value.head(200);
      artifacts.push({
        type: "table",
        data: preview.to_json.callKwargs({ orient: "split" }),
      });
      preview.destroy();
    } else if(value&&typeof value.tolist==='function'&&typeof value.shape!=='undefined'&&Number(value.size)<=400){
      const values=value.tolist(),shape=value.shape;
      artifacts.push({type:'array',data:JSON.stringify({shape:shape.toJs(),values:values.toJs?values.toJs():values},(_,v)=>typeof v==='bigint'?v.toString():typeof v==='number'&&!Number.isFinite(v)?String(v):v)});
      values.destroy?.();shape.destroy?.();
    } else if (value !== undefined && value !== null) {
      stdout +=
        String(value).slice(0, Math.max(0, 1000000 - stdout.length)) + "\n";
    }
    if (value && typeof value.destroy === "function") value.destroy();
    if (runtime.runPython('"matplotlib.pyplot" in __import__("sys").modules')) {
      const plots = await runtime.runPythonAsync(
        'import matplotlib.pyplot as _plt, io as _io, base64 as _base64\n_images=[]\nfor _num in _plt.get_fignums():\n    _buf=_io.BytesIO()\n    _plt.figure(_num).savefig(_buf, format="png", bbox_inches="tight")\n    _images.append(_base64.b64encode(_buf.getvalue()).decode())\n_plt.close("all")\n_images',
      );
      for (const data of plots.toJs())
        artifacts.push({
          type: "image",
          data: "data:image/png;base64," + data,
        });
      plots.destroy();
    }
    self.postMessage({
      status: "completed",
      stdout,
      stderr,
      exit_code: 0,
      execution_time_ms: performance.now() - start,
      artifacts,
    });
  } catch (error) {
    self.postMessage({
      status: "failed",
      stdout,
      stderr: stderr + String(error),
      exit_code: 1,
      execution_time_ms: performance.now() - start,
      artifacts: [],
    });
  } finally {globals?.destroy();}
};
