
from pathlib import Path
p = Path("server/src/config.ts")
s = p.read_text()
old = '''  if (missing.length > 0) {
    throw new Error(
      `CopilotKit Intelligence is required and is not configured. Missing: ${missing.join(", ")}`,
    );
  }
'''
new = '''  // LOCAL PATCH: with no Intelligence settings at all, run on the open-source CopilotKit SSE
  // runtime with in-memory threads. No CopilotKit account or key is needed.
  if (missing.length === 3) {
    return { mode: "local", durableHistory: false, intelligence: LOCAL_INTELLIGENCE };
  }
  if (missing.length > 0) {
    throw new Error(
      `CopilotKit Intelligence is required and is not configured. Missing: ${missing.join(", ")}`,
    );
  }
'''
assert old in s, "old1 missing"
s = s.replace(old, new, 1)
old2 = '''export type RuntimeCapabilities = {
  mode: "intelligence";
  durableHistory: true;
  intelligence: IntelligenceSettings;
};
'''
new2 = '''export type RuntimeCapabilities = {
  mode: "intelligence" | "local";
  durableHistory: boolean;
  intelligence: IntelligenceSettings;
};

/** LOCAL PATCH: placeholder settings for local mode; nothing ever connects to these addresses. */
const LOCAL_INTELLIGENCE: IntelligenceSettings = {
  apiUrl: "http://127.0.0.1:9",
  gatewayWsUrl: "ws://127.0.0.1:9",
  apiKey: "local-no-intelligence",
};
'''
assert old2 in s, "old2 missing"
s = s.replace(old2, new2, 1)
p.write_text(s)
print("config patched")
