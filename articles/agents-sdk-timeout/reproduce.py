"""Independent reproduction of public OpenAI Agents SDK issue #7098.
No API key or Codex binary is used. The local descendant self-exits after 1.8s.
"""
import asyncio
import importlib.metadata
import json
import pathlib
import platform
import sys
import tempfile
import time

from agents.extensions.experimental.codex.exec import CodexExec, CodexExecArgs

HELPER = r'''#!/usr/bin/env python3
import pathlib, subprocess, sys
data = sys.stdin.read()
if data == "descendant":
    subprocess.Popen([sys.executable, "-c", "import time; time.sleep(1.8)"])
else:
    print('{"control":"ok"}', flush=True)
'''

async def run_one(executable, mode):
    start = time.monotonic()
    result = {"mode":mode, "configured_idle_timeout_s":0.2}
    try:
        events = []
        async with asyncio.timeout(5):
            async for line in CodexExec(executable_path=str(executable), env={"PATH":"/usr/bin:/bin"}).run(
                CodexExecArgs(input=mode, idle_timeout_seconds=0.2)
            ):
                events.append(line)
        result.update(status="completed", events=events)
    except RuntimeError as e:
        result.update(status="runtime_error", error=str(e))
    except TimeoutError:
        result.update(status="outer_timeout")
    result["elapsed_s"] = round(time.monotonic()-start,3)
    return result

async def main():
    with tempfile.TemporaryDirectory(prefix="sdk-cleanup-check-") as tmp:
        exe = pathlib.Path(tmp)/"mock-cli"
        exe.write_text(HELPER.replace("/usr/bin/env python3",sys.executable))
        exe.chmod(0o700)
        cases=[]
        for _ in range(3):
            for mode in ("control","descendant"):
                cases.append(await run_one(exe,mode))
        print(json.dumps({"sdk":importlib.metadata.version("openai-agents"),"python":platform.python_version(),"platform":platform.system(),"cases":cases},indent=2))

if __name__ == "__main__":
    asyncio.run(main())
