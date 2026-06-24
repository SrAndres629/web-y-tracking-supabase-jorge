## 2024-05-24 - Accessibility improvements to social media icons
**Learning:** Icon-only links (like social media icons in the footer) often lack accessible names for screen readers, meaning they just announce "link" rather than where the link goes. Adding `aria-hidden="true"` to the inner font-awesome icon while supplying an `aria-label` to the parent anchor ensures proper accessibility without redundancy. Also, keyboard accessibility focus indicators (`focus-visible`) are important.
**Action:** Always add `aria-label` and `focus-visible` classes to icon-only buttons or links.
