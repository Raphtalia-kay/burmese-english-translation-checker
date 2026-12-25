from graph import graph

# LangGraph can describe the graph as Mermaid text
mermaid = graph.get_graph().draw_mermaid()

print(mermaid)

# Save it in a Markdown file, so you can see the picture
with open("graph.md", "w") as f:
    f.write("```mermaid\n" + mermaid + "```\n")

print("Saved to graph.md")

# Also save a small web page that draws the picture in your browser
html = f"""<!DOCTYPE html>
<html><body>
<pre class="mermaid">
{mermaid}
</pre>
<script type="module">
  import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
  mermaid.initialize({{ startOnLoad: true }});
</script>
</body></html>
"""
with open("graph.html", "w") as f:
    f.write(html)

print("Saved to graph.html (open it in your browser)")
