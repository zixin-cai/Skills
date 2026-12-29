# Keep selection and focus visible in forced colors

`prefers-contrast: more` requests stronger contrast. Darken gray text or reduce translucent overlays. With `forced-colors: active`, browsers apply a limited palette and shadows and CSS gradients may disappear. Both can apply. Inspect actual losses and respect the user's palette.

## Two independent toggle buttons

For “Favorites only” and “Unread only”, background selection and shadow focus can both disappear. Synchronize `aria-pressed` with the existing toggle logic. Underline pressed buttons and outline keyboard focus. Apply this to enabled `<button class="filter" aria-pressed="false">` controls.

```css
button.filter[aria-pressed="true"] {
  text-decoration: underline;
  text-underline-offset: 0.2em;
}
@media (forced-colors: active) {
  button.filter { border: 1px solid ButtonText; }
  button.filter:focus-visible {
    outline: 2px solid CanvasText;
    outline-offset: 3px;
  }
}
```

In normal and forced colors press Space on Favorites then Tab to Unread. Only Favorites stays underlined and only Unread shows focus. Move back and check both indicators on Favorites. Check outline clipping. Report the extent of any emulation-only testing.

Add a `CanvasText` border to overlays separated by shadow alone. Label gradient ranges so readers can still match values to objects without the scale.

Adapted system colors and focus handling from [Community-Access contrast-master](https://github.com/Community-Access/accessibility-agents/blob/a538edc9edfb98cdd8bae96d6b79542874b478f7/skills/contrast-master/SKILL.md) and [display preferences](https://github.com/Community-Access/accessibility-agents/blob/a538edc9edfb98cdd8bae96d6b79542874b478f7/skills/contrast-master/references/user-preference-media-queries-prefers.md) (MIT). The two-button test is local.

See [Community-Access · MIT](../THIRD_PARTY_LICENSES/Community-Access--accessibility-agents.txt).
