from setuptools import setup, find_packages

setup(
    name="regex-tester-cli",
    version="1.0.0",
    description="A command-line tool for testing and debugging regular expressions offline",
    author="Developer",
    packages=find_packages(),
    install_requires=[
        "colorama>=0.4.6",
    ],
    entry_points={
        "console_scripts": [
            "regex-test=regex_tester.cli:main",
        ],
    },
    python_requires=">=3.7",
)
