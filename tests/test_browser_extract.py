from __future__ import annotations

from ue5_docs_mcp.quality.browser import extract_dom_inventory_from_html, is_challenge_page


def test_is_challenge_page() -> None:
    assert is_challenge_page("Just a moment...", "Checking your browser before accessing")
    assert is_challenge_page("Verify you are human", "")
    assert not is_challenge_page("Lumen Global Illumination", "Dynamic reflections in UE 5.8")


def test_extract_dom_inventory_from_html() -> None:
    html = """
    <main>
      <h1>Lumen Global Illumination</h1>
      <p>Dynamic GI <a href="/documentation/en-us/unreal-engine/nanite">Nanite</a>.</p>
      <h2>Translucent Reflections</h2>
      <img src="https://dev.epicgames.com/community/api/documentation/image/abc-123" />
      <iframe src="https://dev.epicgames.com/community/api/cms/videos/vid-9/embed.html"></iframe>
      <pre><code>line1\nline2\nline3</code></pre>
      <table><tr><th>A</th><th>B</th></tr></table>
      <script>should_not_appear_in_words();</script>
    </main>
    """
    dom = extract_dom_inventory_from_html(html)
    assert dom["headings"] == ["Lumen Global Illumination", "Translucent Reflections"]
    assert dom["image_keys"] == ["abc-123"]
    assert dom["video_ids"] == ["vid-9"]
    assert dom["code_block_lines"] == [3]
    assert dom["tables"] == 1
    assert "should_not_appear_in_words" not in dom["words"]
