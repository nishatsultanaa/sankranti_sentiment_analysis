from pathlib import Path


def build_html_dashboard(report_json: str, output_path: Path) -> None:
    safe_json = report_json.replace("</", "<\\/")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Sankranthi Sentiment Dashboard</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 24px; background: #f6f7f9; color: #1f2937; }}
    h1 {{ margin-bottom: 6px; }}
    .box {{ background: #ffffff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 16px; margin-bottom: 16px; }}
    .controls {{ display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; }}
    button, input {{ padding: 8px 12px; border: 1px solid #d1d5db; border-radius: 6px; background: #fff; cursor: pointer; }}
    button.active {{ background: #111827; color: #fff; border-color: #111827; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px; }}
    .tag {{ display: inline-block; background: #eef2ff; color: #3730a3; padding: 3px 8px; border-radius: 999px; font-size: 12px; margin: 2px; }}
    pre {{ background: #111827; color: #f9fafb; padding: 14px; border-radius: 8px; overflow-x: auto; font-size: 12px; }}
  </style>
</head>
<body>
  <h1>South India Sankranthi Sentiment Dashboard</h1>
  <div id="summary" class="box"></div>

  <div class="controls">
    <button id="btn-ALL" class="active" onclick="selectState('ALL')">All States</button>
    <span id="state-buttons"></span>
    <input id="search" type="text" placeholder="Filter by keyword..." oninput="render()" />
  </div>

  <div id="cards" class="grid"></div>

  <div class="box">
    <strong>Raw Consolidated JSON</strong>
    <pre id="raw-json"></pre>
  </div>

  <script>
    const data = {safe_json};
    let selectedState = "ALL";

    document.getElementById("summary").innerHTML = `
      <p><strong>Overall Outlook:</strong> ${{data.overall_south_india_outlook}}</p>
      <p><strong>Chain-of-Thought Summary:</strong> ${{data.chain_of_thought_summary}}</p>
    `;
    document.getElementById("raw-json").textContent = JSON.stringify(data, null, 2);

    const btnContainer = document.getElementById("state-buttons");
    data.state_wise_analysis.forEach(item => {{
      const btn = document.createElement("button");
      btn.id = "btn-" + item.state;
      btn.textContent = item.state;
      btn.onclick = () => selectState(item.state);
      btnContainer.appendChild(btn);
    }});

    function selectState(state) {{
      selectedState = state;
      document.querySelectorAll(".controls button").forEach(b => b.classList.remove("active"));
      document.getElementById("btn-" + state).classList.add("active");
      render();
    }}

    function render() {{
      const q = document.getElementById("search").value.toLowerCase().trim();
      const filtered = data.state_wise_analysis.filter(item => {{
        const matchesState = selectedState === "ALL" || item.state === selectedState;
        const text = JSON.stringify(item).toLowerCase();
        return matchesState && (!q || text.includes(q));
      }});

      document.getElementById("cards").innerHTML = filtered.map(item => `
        <div class="box">
          <h3>${{item.state}} — ${{item.festival_local_name}}</h3>
          <p><strong>Cultural:</strong> ${{item.cultural_sentiment}}</p>
          <p><strong>Business:</strong> ${{item.business_sentiment}}</p>
          <p><strong>Harvesting:</strong> ${{item.harvesting_sentiment}}</p>
          <div><strong>Regions:</strong> ${{item.business_regions.map(r => `<span class="tag">${{r}}</span>`).join("")}}</div>
          <div style="margin-top:8px;"><strong>Portals:</strong> ${{item.recommended_tracking_portals.join(", ")}}</div>
        </div>
      `).join("");
    }}

    render();
  </script>
</body>
</html>
"""
    output_path.write_text(html, encoding="utf-8")
