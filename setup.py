from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="esm2",
    version="0.1.0",
    author="Evolutionary Scale Modeling Team",
    author_email="ericajayasundera@gmail.com",
    description="A Python framework for Evolutionary Scale Modeling",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ericajayaESM-2/ESM-2",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.21.0",
        "pandas>=1.3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.2.5",
            "black>=21.7b0",
            "flake8>=3.9.2",
            "mypy>=0.910",
            "pytest-cov>=2.12.1",
        ],
    },
)