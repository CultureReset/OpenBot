
from pathlib import Path
import re
p = Path("server/src/copilot.ts")
s = p.read_text()
old = '''  const runtime = new CopilotRuntime({
    // `mode` is inferred from the presence of `intelligence`; passing it is a type error.
'''
assert old in s, "ctor not found"
new = '''  // LOCAL PATCH: local mode runs the open-source CopilotKit SSE runtime with in-memory threads.
  const localMode = config.runtime.mode === "local";
  const runtime = new CopilotRuntime({
    // `mode` is inferred from the presence of `intelligence`; passing it is a type error.
    ...(localMode ? { runner: new InMemoryAgentRunner() } : {}),
'''
s = s.replace(old, new, 1)
old2 = '''    intelligence: intelligenceClient,
'''
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, '''    ...(localMode ? {} : { intelligence: intelligenceClient }),
''', 1)
old3 = '''    licenseToken: intelligence.licenseToken,'''
assert old3 in s
s = s.replace(old3, '''    ...(localMode ? {} : { licenseToken: intelligence.licenseToken }),''', 1)
m = re.search(r'import \{([^}]*)\} from "@copilotkit/runtime/v2";', s)
assert m, "import not found"
if "InMemoryAgentRunner" not in m.group(1):
    s = s[:m.start(1)] + m.group(1).rstrip() + "\n  InMemoryAgentRunner,\n" + s[m.end(1):]
p.write_text(s)
print("copilot patched")
