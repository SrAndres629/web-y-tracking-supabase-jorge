## 2025-03-15 - Add ARIA Labels and Focus States to Social Links
**Learning:** Social media icon links in the footer lacked accessible names (`aria-label`) for screen readers and visible focus states for keyboard navigation, making them inaccessible.
**Action:** Add descriptive `aria-label`s, `aria-hidden="true"` to the decorative icon, and `focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-luxury-gold` classes to all icon-only interactive elements.
