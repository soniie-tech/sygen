from jinja2 import Environment, FileSystemLoader
from pathlib import Path


class Generator:
    """
    SyGen Core Generator Engine
    Loads templates and renders them into real files
    """

    def __init__(self, templates_dir):
        self.templates_dir = str(templates_dir)
        self.env = Environment(loader=FileSystemLoader(self.templates_dir))

    def generate(self, template_name, output_path, context):
        """Generate a single file from a template"""

        # Load the template
        template = self.env.get_template(template_name)

        # Render with context values
        content = template.render(**context)

        # Create output folder if needed
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        # Write the file
        output.write_text(content, encoding="utf-8")
        print(f"Generated: {output.resolve()}")

        return output
