import os

class EmailRenderer:
    def __init__(self, template_dir="email_templates"):
        self.template_dir = template_dir
        self.header_path = os.path.join(template_dir, "header.html")
        self.footer_path = os.path.join(template_dir, "footer.html")

    def _read_file(self, path):
        if not os.path.exists(path):
            return f"<!-- Missing template: {path} -->"
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    def render(self, body_template_name, context=None):
        if context is None:
            context = {}

        # Load templates
        header = self._read_file(self.header_path)
        footer = self._read_file(self.footer_path)
        body_path = os.path.join(self.template_dir, body_template_name)
        body = self._read_file(body_path)

        # Merge
        full_email = f"{header}\n{body}\n{footer}"

        # Substitute placeholders
        # We start with some global defaults
        full_context = {
            "business_name": "GoNow",
            "support_link": "mailto:support@gonow.com",
            "year": "2026",
            "first_name": "Customer",
            "launch_city": "Bethesda"
        }
        full_context.update(context)

        for key, value in full_context.items():
            placeholder = "{{" + key + "}}"
            full_email = full_email.replace(placeholder, str(value))
        
        return full_email
