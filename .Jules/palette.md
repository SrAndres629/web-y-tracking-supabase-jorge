## 2026-07-01 - Enhance Footer Social Links Accessibility
**Learning:** Found that social media icons in the footer were lacking accessible names and clear focus indicators, which is a common pattern for icon-only links. Using aria-label on the anchor and aria-hidden on the icon is the standard fix.
**Action:** Always check icon-only links for aria-label and ensure focus-visible classes are present for keyboard accessibility.
