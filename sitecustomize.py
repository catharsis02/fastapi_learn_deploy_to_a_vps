# sitecustomize.py
"""
Auto-loaded by the Python interpreter at startup (if this file is
anywhere on sys.path). Used here to force the SelectorEventLoop
policy on Windows *before* uvicorn/fastapi ever touch asyncio,
working around the uvicorn 0.36+ regression that ignores a policy
set inside your own main.py before uvicorn.run().
"""

import sys

if sys.platform == "win32":
    import asyncio

    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
