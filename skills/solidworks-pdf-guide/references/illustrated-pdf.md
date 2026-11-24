# Illustrated PDF pattern

Use this for the user's Chinese tutorial format. Keep the user's PDF request in scope and adapt the number of pages to the complexity of the problem.

## Page recipe

| Section | What the learner sees |
| --- | --- |
| Page title | The action for the current screen or feature, such as “点 Front Plane，打开第一张草图” |
| Figure | The relevant toolbar, property panel, sketch, or model state. Numbered cues point at buttons, faces, edges, points, or input boxes |
| Numbered instructions | The selection order and actual clicks or keystrokes. Use the exact UI label with a Chinese explanation where helpful |
| Result check | A visible result such as a closed sketch, an inward cut arrow, or two instances on the selected side |

Split long actions at natural screen transitions. A useful progression is to illustrate the setup, opening a sketch, click order, dimensions and relations, feature options, and the expected result. Add pages for later features according to the actual part. Keep every intermediate drawing consistent with features already applied. For a difficult face selection, pair an isometric selection highlight with the matching normal-to sketch view. Mark illustrative panels as 界面示意 and avoid copying menus from an unrelated release.

**Example action with a matching cue**

> **2. 点 Sketch → Rectangle ▼ → Center Rectangle（中心矩形）。** 先单击原点作为中心，再单击右上角落下外框，按 Esc 结束。图中 ② 指向工具的下拉项，A 和 B 分别指向两次单击的落点。

Show the actual relevant command. For point-to-point dimensions, distinguish the horizontal, vertical, and aligned previews. For an extruded cut, show which way the arrow points and where the cut stops. Match displayed depths and the stated units. If a value comes from the difference of two drawing dimensions, show the calculation near its input box.

## Bundled renderer

Use the helper for repeatable A4 layout with selectable Chinese text, image cards, step badges, bookmarks, and optional help links. Draw dimensioned geometry and UI crops first, then write the content manifest. Use sufficiently detailed PNG or JPEG images with uncluttered backgrounds. Treat the preview as a layout check and verify geometric correctness against the problem separately.

`scripts/render_guide.py` uses Python, ReportLab, Pillow (for JPEG/PNG loading), and fontTools. For Linux with fontconfig it selects a Simplified Chinese Noto font. Alternatively, pass `--font` a CJK TrueType or OpenType font and `--font-index` for a specific face in a font collection. Use a suitable alternative PDF workflow if these dependencies or a CJK font are unavailable.

```bash
python3 /path/to/skill/scripts/render_guide.py guide.json SolidWorks_Q2_Illustrated_Guide.pdf
```

Example manifest for a page. Image paths are relative to the manifest. `target` and optional `badge` are normalized `[x, y]` coordinates from the top left of the image itself. Reuse a step number on multiple figures if one operation spans views. The renderer uses the steps' list order for numbering.

```json
{
  "title": "安装板建模图解 · SolidWorks 2026",
  "footer": "操作示意 · 图纸尺寸单位 mm",
  "pages": [
    {
      "title": "从原点开始画中心矩形",
      "section": "底板 / 草图 1",
      "lead": "先在 Top Plane 上打开草图。",
      "figures": [
        {
          "file": "rectangle-menu-and-origin.png",
          "caption": "矩形菜单与草图落点",
          "marks": [
            {"step": 1, "target": [0.22, 0.25], "badge": [0.12, 0.15]},
            {"step": 2, "target": [0.64, 0.62], "badge": [0.73, 0.76]}
          ]
        }
      ],
      "steps": [
        {"action": "在 Sketch 工具栏展开 Rectangle", "detail": "点小三角，在菜单里点 Center Rectangle。"},
        {"action": "单击原点，再单击右上角", "detail": "第一下定中心，第二下定外框。按 Esc 结束画矩形。"}
      ],
      "check": "矩形中心和红色原点重合。",
      "source": {
        "label": "SOLIDWORKS 2026 帮助 · 矩形",
        "url": "https://help.solidworks.com/2026/english/SolidWorks/sldworks/c_Rectangles.htm"
      }
    }
  ]
}
```

A page needs a title and at least one step. The illustration, caption, marks, lead, check, section label, and source link fields can be supplied as shown. Use one or two figure panels per row and split pages at useful operation boundaries if the page overflows. Illustrator and renderer notes are working materials. Deliver the finished PDF to the user.

## Final review

Render with the available PDF tooling, for example `pdftoppm -r 110 -png file.pdf review`, and visually inspect all pages. Compare the labels and numbers with the steps. Check that the panels distinguish commands like **Sketch** (tab) and **Sketch** (button), the selected plane and newly generated face, or a depth input and a sketch dimension. Confirm that arcs, diameters, and Chinese characters render without missing glyphs. Recheck the file link after saving.
