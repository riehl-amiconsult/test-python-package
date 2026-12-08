import sys

from setuptools import find_packages, setup

print("Hello world!")
sys.exit(1)

setup(
    # --- Grunddaten ---
    name="my_package",
    version="0.1.0",
    description="Ein Beispiel-Package, das zeigt, wie ein setup.py aussieht.",
    # --- Autor:in ---
    author="Hannes Riehl",
    author_email="riehl@amiconsult.de",
    # --- Klassifikatoren (PyPI-Metadaten) ---
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    # --- Python-Anforderung ---
    python_requires=">=3.9",
    # --- Package-Discovery ---
    # Bei src-Layout: package_dir + find_packages(where="src")
    package_dir={"": "src"},
    packages=find_packages(where="src", exclude=["tests", "tests.*"]),
    # --- Abhängigkeiten (Laufzeit) ---
    install_requires=[
        "requests>=2.31.0",
        "pydantic>=2.0.0",
        "python-dotenv>=1.0.0",
    ],
    # --- Entwicklungs-Abhängigkeiten (optionale Extras) ---
    extras_require={
        "dev": [
            "pytest>=8.0",
            "pytest-cov>=5.0",
            "flake8>=7.0",
            "black>=24.0",
            "mypy>=1.8",
            "build>=1.0",
            "twine>=5.0",
        ],
        "docs": [
            "sphinx>=7.0",
        ],
    },
    # --- Daten-Dateien im Package (z. B. Templates, JSON) ---
    # include_package_data=True liest MANIFEST.in bzw. SCM mit ein
    include_package_data=True,
    # --- Konsolen-Kommandos / Entry Points ---
    entry_points={
        "console_scripts": [
            "my-package = my_package.cli:main",
        ],
    },
    # --- Eigenes Keyword-Set für PyPI-Suche ---
    keywords="beispiel, template, iam, demo",
    # --- Nicht-Py-Dateien als Paketdaten durchreichen (mit package_dir) ---
    zip_safe=False,
)
