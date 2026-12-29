# Balance icon weight and position

Keep buttons, targets and artboards identical. Compare visible silhouettes and adjust shapes inside the board. Prefer the existing library's keylines.

## Compare filled shapes on a 24 × 24 board

Use the top left as origin. These starting points help spot undersized circles and left-heavy play symbols.

| Shape | SVG geometry | Check |
|---|---|---|
| Square | `x="3" y="3" width="18" height="18"` | Baseline |
| Circle | `cx="12" cy="12" r="10"` | Compare with diameter 18 for corner whitespace |
| Horizontal rectangle | `x="2" y="4" width="20" height="16"` | Swap width and height and start at (4, 2) to stay centered |
| Play | `points="5,3 19,12 5,21"` | Compare with a one-unit shift right inside a circular button |

Compare outer stroke edges. For outer diameter 20 with centered stroke 2, use radius 9. Radius 10 yields outer diameter 22.

## Decide on small variants in context

Pair real labels and icons using `inline-flex` and `align-items: center`. Inspect light and dark surfaces at 16, 20 and 24 pixels as used. Separate font whitespace from internal icon offsets before moving a row.

A two-unit stroke on a 24-unit board becomes about 1.33 CSS pixels at 16. If gaps close or lines blur, compare a simplified 16-unit redraw. Zoom to diagnose and decide at actual size.

Adapted keylines, optical correction, label alignment and size checks from [ArnavPuri icon-design](https://github.com/ArnavPuri/designskills/blob/a2196abf00ec9a2ef149b745fb74025ddd64fc6e/skills/icon-design/SKILL.md) (MIT). Coordinates and stroke calculations support local checks.

See [ArnavPuri · MIT](../THIRD_PARTY_LICENSES/ArnavPuri--designskills.txt).
