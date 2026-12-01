p = "static/index.html"
s = open(p, encoding="utf-8-sig").read()

if "id=\"jobs\"" in s:
    print("already patched")
    raise SystemExit

# 1. Jobs card (before Recent calls card)
marker_html = '  <div class="card">\n    <div class="muted" style="margin-bottom:6px">Recent calls</div>'
jobs_html = '''  <div class="card">
    <div class="muted" style="margin-bottom:6px">Jobs</div>
    <div id="jobs" class="muted">No jobs yet.</div>
  </div>

'''
if marker_html not in s:
    print("HTML marker not found, tell me")
    raise SystemExit
s = s.replace(marker_html, jobs_html + marker_html, 1)

# 2. Replace run handler (up to the refresh() call at the end)
start = s.index('$("run").onclick = async () => {')
end = s.index('refresh();\nsetInterval(refresh, 10000);')

new_js = '''$("run").onclick = async () => {
  const task = $("task").value.trim();
  if (!task) return;
  $("run").disabled = true;
  $("result").textContent = "";
  try {
    const res = await fetch("/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json", "x-api-key": getKey() },
      body: JSON.stringify({ task: task, files_touched: parseInt($("files").value) || 1 })
    });
    const d = await res.json();
    if (!res.ok) {
      $("result").textContent = "Error: " + (d.detail || res.status);
    } else {
      $("task").value = "";
      $("result").textContent = "Started job " + d.job_id + ". Watch the Jobs list below.";
    }
  } catch (e) {
    $("result").textContent = "Request failed.";
  }
  $("run").disabled = false;
  loadJobs();
};

async function loadJobs() {
  const key = getKey();
  if (!key) return;
  try {
    const res = await fetch("/tasks", { headers: { "x-api-key": key } });
    if (!res.ok) return;
    const d = await res.json();
    const box = $("jobs");
    box.textContent = "";
    if (!d.jobs.length) { box.textContent = "No jobs yet."; return; }
    d.jobs.forEach(j => {
      const div = document.createElement("div");
      div.style.cssText = "padding:8px 0; border-bottom:1px solid var(--line); font-size:13px; white-space:pre-wrap";
      let label = j.status.toUpperCase().replace("_", " ");
      let text = "[" + label + "] " + j.task + " (id " + j.id + ")";
      if (j.status === "waiting_approval") text += "\\n  Check your phone: " + j.detail;
      else if (j.status === "running") text += "\\n  " + j.detail;
      else if (j.status === "completed") text += "\\n  Total: $" + j.task_total.toFixed(5) + " | " + j.steps.map(x => x.agent + ":" + x.model.replace("claude-", "")).join(", ");
      else if (j.status === "stopped" || j.status === "failed") text += "\\n  " + (j.error || "");
      div.textContent = text;
      div.className = j.status === "completed" ? "good" : (j.status === "stopped" || j.status === "failed") ? "err" : "";
      box.appendChild(div);
    });
  } catch (e) {}
}

'''
s = s[:start] + new_js + s[end:]

# 3. Poll jobs every 3s and refresh spend when jobs change
s = s.replace('refresh();\nsetInterval(refresh, 10000);',
              'refresh();\nloadJobs();\nsetInterval(refresh, 10000);\nsetInterval(loadJobs, 3000);', 1)

open(p, "w", encoding="utf-8").write(s)
print("dashboard patched")
