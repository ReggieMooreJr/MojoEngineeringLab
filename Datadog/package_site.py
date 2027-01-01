"""Package public assets and inject the shared opt-in monitoring service."""
import json
import os
import shutil
from pathlib import Path

out = Path("dist")
shutil.copytree("public", out, dirs_exist_ok=True)
shutil.copyfile("Datadog/DatadogService.js", out / "datadog-service.js")
config = dict(enabled=os.getenv("DD_RUM_ENABLED") == "true",
              applicationId=os.getenv("DD_RUM_APPLICATION_ID", ""),
              clientToken=os.getenv("DD_RUM_CLIENT_TOKEN", ""),
              site=os.getenv("DD_SITE") or "datadoghq.com")
(out / "datadog-config.js").write_text("window.MOJO_DATADOG_CONFIG = " + json.dumps(config) + ";\n")
for page in out.rglob("*.html"):
    import posixpath
    prefix = posixpath.relpath(out.as_posix(), page.parent.as_posix())
    html = page.read_text()
    if "</head>" not in html.lower():
        raise ValueError(f"Missing head in {page}")
    import re
    tags = f'<script defer src="{prefix}/datadog-config.js"></script><script defer src="{prefix}/datadog-service.js"></script>'
    page.write_text(re.sub(r"</head>", lambda _: tags + "</head>", html, count=1, flags=re.I))
