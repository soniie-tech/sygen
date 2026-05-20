from pathlib import Path
from .generator import Generator

# Default templates directory
TEMPLATES_DIR = Path(__file__).parent.parent / "templates"


def generate_react_component(component_name, author, props):
    """Generate a full React component structure"""
    print(f"\nGenerating React component: {component_name}")
    print("=" * 40)

    gen = Generator(TEMPLATES_DIR)
    output_dir = Path("output") / "react" / component_name

    files = [
        ("react.component.jsx.jinja", f"{output_dir}/{component_name}.jsx"),
        ("react.test.jsx.jinja",      f"{output_dir}/{component_name}.test.jsx"),
        ("react.css.jinja",           f"{output_dir}/{component_name}.css"),
        ("react.index.js.jinja",      f"{output_dir}/index.js"),
    ]

    context = {
        "component_name": component_name,
        "author": author,
        "props": props
    }

    for template_name, output_path in files:
        gen.generate(template_name, output_path, context)

    print(f"\nDone! {component_name} React component generated!")


def generate_fastapi_endpoint(resource_name, author, methods):
    """Generate a full FastAPI endpoint structure"""
    print(f"\nGenerating FastAPI endpoint: {resource_name}")
    print("=" * 40)

    gen = Generator(TEMPLATES_DIR)
    output_dir = Path("output") / "fastapi" / resource_name

    files = [
        ("fastapi.router.py.jinja",  f"{output_dir}/router.py"),
        ("fastapi.models.py.jinja",  f"{output_dir}/models.py"),
        ("fastapi.schemas.py.jinja", f"{output_dir}/schemas.py"),
        ("fastapi.tests.py.jinja",   f"{output_dir}/tests.py"),
    ]

    context = {
        "resource_name": resource_name,
        "author": author,
        "methods": methods
    }

    for template_name, output_path in files:
        gen.generate(template_name, output_path, context)

    print(f"\nDone! FastAPI endpoint for {resource_name} generated!")


def generate_crud(model_name, author, fields):
    """Generate a full CRUD structure"""
    print(f"\nGenerating CRUD for: {model_name}")
    print("=" * 40)

    gen = Generator(TEMPLATES_DIR)
    output_dir = Path("output") / "crud" / model_name

    files = [
        ("crud.model.py.jinja",      f"{output_dir}/model.py"),
        ("crud.controller.py.jinja", f"{output_dir}/controller.py"),
        ("crud.routes.py.jinja",     f"{output_dir}/routes.py"),
        ("crud.validator.py.jinja",  f"{output_dir}/validator.py"),
        ("crud.tests.py.jinja",      f"{output_dir}/tests.py"),
    ]

    context = {
        "model_name": model_name,
        "author": author,
        "fields": fields
    }

    for template_name, output_path in files:
        gen.generate(template_name, output_path, context)

    print(f"\nDone! Full CRUD for {model_name} generated!")


def inject_into_file(file_path, marker, new_code):
    """Inject code into an existing file at a marker"""
    path = Path(file_path)

    if not path.exists():
        print(f"File not found: {file_path}")
        return

    content = path.read_text(encoding="utf-8")

    if new_code in content:
        print(f"Already exists - skipping.")
        return

    if marker not in content:
        print(f"Marker not found!")
        return

    updated = content.replace(marker, marker + "\n" + new_code)
    path.write_text(updated, encoding="utf-8")
    print(f"Injected into: {path.resolve()}")
