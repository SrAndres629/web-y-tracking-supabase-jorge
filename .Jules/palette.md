## 2026-06-22 - Add A11y Attributes and Focus Rings to Footer Social Links
**Learning:** Icon-only social links in footer components need explicit `aria-label`s to be screen reader accessible. Additionally, these links must have clear focus states for keyboard users.
**Action:** Always verify decorative icons have `aria-hidden="true"` and their parent anchors define `aria-label`. Use Tailwind's `focus-visible` utility classes to add visible focus rings without disrupting mouse interactions.
