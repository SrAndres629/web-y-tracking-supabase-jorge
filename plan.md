1. Use `git diff api/templates/components/footer.html api/templates/components/navbar.html` to review the modifications preserved from exploration.
2. Run frontend template tests using `./venv/bin/pytest tests/frontend/`.
3. Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done.
4. Create a pull request using `submit` on branch `palette-a11y-icon-links` with the following message:
Title: "🎨 Palette: Add accessibility attributes to icon links and buttons"
Description: "
💡 What: Added ARIA labels and `focus-visible` keyboard accessibility styles to icon-only links and mobile menu buttons.
🎯 Why: To ensure screen readers announce these interactive elements correctly (in Spanish) and to improve visibility for keyboard users during navigation.
📸 Before/After: Visuals remain unchanged for mouse users.
♿ Accessibility: Added `aria-label` to social links and menu buttons, `aria-hidden='true'` to purely decorative `<i>` tags, and `focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-luxury-gold` for keyboard focus states.
"
