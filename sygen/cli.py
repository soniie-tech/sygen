import argparse
from .commands import (
    generate_react_component,
    generate_fastapi_endpoint,
    generate_crud,
    inject_into_file
)


def main():
    """SyGen CLI Entry Point"""
    parser = argparse.ArgumentParser(
        description="SyGen - Python Scaffolding Tool by Sally"
    )

    subparsers = parser.add_subparsers(dest="command")

    # react command
    react_parser = subparsers.add_parser("react", help="Generate React component")
    react_parser.add_argument("--name", type=str, required=True)
    react_parser.add_argument("--author", type=str, required=True)
    react_parser.add_argument("--props", type=str, default="className,children")

    # fastapi command
    api_parser = subparsers.add_parser("fastapi", help="Generate FastAPI endpoint")
    api_parser.add_argument("--name", type=str, required=True)
    api_parser.add_argument("--author", type=str, required=True)
    api_parser.add_argument("--methods", type=str, default="GET,POST")

    # crud command
    crud_parser = subparsers.add_parser("crud", help="Generate CRUD structure")
    crud_parser.add_argument("--name", type=str, required=True)
    crud_parser.add_argument("--author", type=str, required=True)
    crud_parser.add_argument("--fields", type=str, default="name,description")

    # inject command
    inj_parser = subparsers.add_parser("inject", help="Inject code into file")
    inj_parser.add_argument("--file", type=str, required=True)
    inj_parser.add_argument("--marker", type=str, required=True)
    inj_parser.add_argument("--code", type=str, required=True)

    args = parser.parse_args()

    if args.command == "react":
        props = [p.strip() for p in args.props.split(",")]
        generate_react_component(args.name, args.author, props)

    elif args.command == "fastapi":
        methods = [m.strip() for m in args.methods.split(",")]
        generate_fastapi_endpoint(args.name, args.author, methods)

    elif args.command == "crud":
        fields = [f.strip() for f in args.fields.split(",")]
        generate_crud(args.name, args.author, fields)

    elif args.command == "inject":
        inject_into_file(args.file, args.marker, args.code)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
