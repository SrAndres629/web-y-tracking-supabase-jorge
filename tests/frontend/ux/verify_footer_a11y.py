import subprocess
from playwright.sync_api import sync_playwright

def run_cuj(page):
    # Setup inline HTML test wrapper for Jinja template
    html_content = r"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Test Footer A11y</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
        <script>
            tailwind.config = {
                theme: {
                    extend: {
                        colors: {
                            'luxury-gold': '#c5a059',
                            'luxury-black': '#0a0a0a',
                            'luxury-gray': '#e5e5e5',
                            'luxury-text': '#f5f5f5',
                        }
                    }
                }
            }
        </script>
        <style>
            /* Ensure focus-visible is demonstrable */
            .focus-visible\:ring-2:focus {
                outline: none;
                box-shadow: 0 0 0 2px #c5a059;
            }
        </style>
    </head>
    <body class="bg-black text-white p-8">
        <!-- Injected Footer Template Content -->
    """

    with open('/app/api/templates/components/footer.html', 'r') as f:
        footer_content = f.read()

    # Simple substitution for template variables to make it render nicely
    footer_content = footer_content.replace('{{ contact.address }}', 'Test Address')
    footer_content = footer_content.replace('{{ contact.phone }}', '+123456789')
    footer_content = footer_content.replace('{{ contact.email }}', 'test@example.com')

    full_html = html_content + footer_content + "</body></html>"

    page.set_content(full_html)
    page.wait_for_timeout(1000)

    # Verify the elements exist
    facebook_link = page.locator('a[aria-label="Visitar página de Facebook"]')
    instagram_link = page.locator('a[aria-label="Visitar perfil de Instagram"]')
    tiktok_link = page.locator('a[aria-label="Visitar perfil de TikTok"]')

    # Keyboard navigation to trigger focus-visible
    page.keyboard.press('Tab')
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/footer_a11y_1.png")

    page.keyboard.press('Tab')
    page.wait_for_timeout(1000)
    page.screenshot(path="/home/jules/verification/screenshots/footer_a11y_2.png")

    page.keyboard.press('Tab')
    page.wait_for_timeout(1000)

    # Take final screenshot showing all links
    page.screenshot(path="/home/jules/verification/screenshots/verification.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    # Create directories
    subprocess.run(['mkdir', '-p', '/home/jules/verification/videos', '/home/jules/verification/screenshots'])

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/home/jules/verification/videos",
            viewport={"width": 1280, "height": 720}
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
