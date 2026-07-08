## 2026-07-08 - Accessible Social Icons
**Learning:** Icon-only links in the footer using FontAwesome (`<i>`) are completely invisible or unintelligible to screen readers without descriptive text, and they lacked a clear focus state for keyboard navigation.
**Action:** When creating icon-only social or utility links, always ensure the parent `<a>` tag has a descriptive `aria-label` (e.g., "Perfil de Facebook"), the child icon has `aria-hidden="true"`, and the parent has explicit `focus-visible` styles mapped to the brand's primary color (e.g., `focus-visible:ring-luxury-gold`).
