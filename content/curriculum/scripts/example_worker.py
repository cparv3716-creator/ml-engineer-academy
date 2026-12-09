"""Trusted developer fixtures only; fresh globals, shared import cache. Not a sandbox."""
import contextlib
import io
import json
import sys
import traceback

for line in sys.stdin:
    item = json.loads(line)
    stdout, stderr = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            exec(compile(item['code'], item['id'], 'exec'), {'__name__':'__main__'})
        result = {'id':item['id'],'success':True,'stdout':stdout.getvalue(),'stderr':stderr.getvalue()}
    except BaseException as error:
        result = {'id':item['id'],'success':False,'error':traceback.format_exc(),
                  'raised': {'type': type(error).__name__, 'message': str(error)},
                  'stdout': stdout.getvalue(), 'stderr': stderr.getvalue()}
    print(json.dumps(result),flush=True)
