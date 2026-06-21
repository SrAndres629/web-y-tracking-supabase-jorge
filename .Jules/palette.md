## 2024-06-21 - Added Accessibility Attributes to Social Links & Mobile Menu

**Learning:** Purely decorative icon fonts (like `fab fa-facebook-f`) inside anchor tags or buttons are read aloud awkwardly or missed entirely by screen readers unless explicitly hidden with `aria-hidden="true"` and provided a descriptive `aria-label` on the parent interactive element. Furthermore, custom Tailwind utility classes like `focus-visible:ring-2 focus-visible:ring-luxury-gold` are essential for providing clear keyboard navigation visual states without negatively impacting the default mouse-click experience.

**Action:** Consistently apply `aria-hidden="true"` to all decorative <i> icons within buttons and links across the platform, ensure proper `aria-label`s are set in Spanish, and enforce the `focus-visible` ring styling pattern for all interactive components.
