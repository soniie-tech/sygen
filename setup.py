from setuptools import setup, find_packages

setup(
    name="sygen",
    version="1.0.0",
    author="Sally",
    description="SyGen - A Python scaffolding tool",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "jinja2",
        "pyyaml",
    ],
    entry_points={
        "console_scripts": [
            "sygen=sygen.cli:main",
        ],
    },
    python_requires=">=3.8",
)
