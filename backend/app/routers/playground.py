"""Code playground API — run Python code safely."""
import subprocess
import sys
import tempfile
import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api/playground", tags=["Playground"])


class CodeRunRequest(BaseModel):
    code: str
    language: str = "python"


class CodeRunResponse(BaseModel):
    output: str
    error: str = ""
    success: bool = True


# Dangerous imports/functions to block
BLOCKED_KEYWORDS = [
    "import os", "import sys", "import subprocess", "import shutil",
    "__import__", "exec(", "eval(", "open(", "compile(",
    "import socket", "import http", "import urllib",
    "import ctypes", "import signal", "import threading",
    "rmtree", "remove", "unlink", "rmdir",
]


@router.post("/run", response_model=CodeRunResponse)
def run_code(request: CodeRunRequest):
    """Execute Python code in a sandboxed subprocess with timeout."""
    if request.language != "python":
        return CodeRunResponse(
            output="",
            error="Only Python execution is supported on the server. HTML/CSS/JS run in the browser.",
            success=False,
        )

    code = request.code.strip()
    if not code:
        return CodeRunResponse(output="", error="No code provided", success=False)

    # Safety check
    code_lower = code.lower()
    for keyword in BLOCKED_KEYWORDS:
        if keyword.lower() in code_lower:
            return CodeRunResponse(
                output="",
                error=f"Security Error: '{keyword}' is not allowed in the playground for safety reasons.",
                success=False,
            )

    # Write to temp file and execute
    try:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8") as f:
            f.write(code)
            temp_path = f.name

        result = subprocess.run(
            [sys.executable, temp_path],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=tempfile.gettempdir(),
        )

        output = result.stdout
        error = result.stderr

        if result.returncode != 0:
            return CodeRunResponse(output=output, error=error, success=False)

        return CodeRunResponse(output=output, error="", success=True)

    except subprocess.TimeoutExpired:
        return CodeRunResponse(
            output="",
            error="Execution timed out (10 second limit). Check for infinite loops.",
            success=False,
        )
    except Exception as e:
        return CodeRunResponse(output="", error=str(e), success=False)
    finally:
        try:
            os.unlink(temp_path)
        except Exception:
            pass
