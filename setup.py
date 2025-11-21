# Setup Configuration for PuTTY Configuration Exporter
# ===================================================

from setuptools import setup, find_packages

# Read the README file for long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements from requirements.txt
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="putty-manager",
    version="1.0.0",
    author="PuTTY-Manager Contributors",
    author_email="contributors@putty-manager.dev",
    description="A comprehensive tool to export and import PuTTY configurations including sessions, tunnels, and host keys",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/PuTTY-Manager",
    py_modules=["putty_config_exporter", "putty_config_importer"],
    install_requires=requirements,
    python_requires=">=3.7",
    license="MIT",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: System Administrators",
        "Intended Audience :: Developers",
        "Topic :: System :: Systems Administration",
        "Topic :: System :: Networking",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8", 
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: Microsoft :: Windows",
        "Environment :: Console",
        "Natural Language :: English",
    ],
    keywords="putty ssh configuration export import registry backup tunnels migration",
    entry_points={
        "console_scripts": [
            "putty-export=putty_config_exporter:main",
            "putty-import=putty_config_importer:main",
        ],
    },
    project_urls={
        "Documentation": "https://github.com/yourusername/PuTTY-Manager/README.md",
        "Source": "https://github.com/yourusername/PuTTY-Manager",
        "Bug Tracker": "https://github.com/yourusername/PuTTY-Manager/issues",
        "Changelog": "https://github.com/yourusername/PuTTY-Manager/CHANGELOG.md",
        "Contributing": "https://github.com/yourusername/PuTTY-Manager/CONTRIBUTING.md",
    },
)