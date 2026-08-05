import asyncio
import importlib.util
import json
import os
import shutil
from typing import Any, Dict, List, Optional


def module_available(name: str) -> bool:
    return importlib.util.find_spec(name) is not None


def resolve_binary(env_var: str, default_name: str) -> Optional[str]:
    configured = os.getenv(env_var)
    if configured and os.path.exists(configured):
        return configured
    return shutil.which(default_name)


async def run_command(args: List[str], timeout: int = 20) -> Dict[str, Any]:
    try:
        process = await asyncio.create_subprocess_exec(
            *args,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=timeout)
        return {
            "available": True,
            "returncode": process.returncode,
            "stdout": stdout.decode(errors="replace"),
            "stderr": stderr.decode(errors="replace"),
        }
    except FileNotFoundError:
        return {"available": False, "returncode": None, "stdout": "", "stderr": "binary not found"}
    except asyncio.TimeoutError:
        return {"available": True, "returncode": None, "stdout": "", "stderr": "command timed out"}


def parse_json_array(payload: str) -> Any:
    try:
        data = json.loads(payload)
        if isinstance(data, list) and data:
            return data[0]
        return data
    except json.JSONDecodeError:
        return {}
