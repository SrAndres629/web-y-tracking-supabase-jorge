## 2026-06-20 - Adding ARIA labels to social links
**Learning:** Icon-only social links need descriptive `aria-label` attributes for screen readers. The `<i>` tags should be hidden with `aria-hidden="true"` to prevent redundant announcements. Also, ensuring keyboard focus visibility with Tailwind's `focus-visible` utility classes enhances accessibility for keyboard navigators.
**Action:** When adding icon-only links, always include a descriptive `aria-label` on the parent anchor tag, set `aria-hidden="true"` on the decorative child element, and provide proper focus states.
