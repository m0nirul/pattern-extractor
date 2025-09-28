import setuptools

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

def get_requirements(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]

setuptools.setup(
    name="pattern-extractor",
    version="0.1.0",
    author="Your Name", # Replace with your name
    author_email="your.email@example.com", # Replace with your email
    description="A Python tool to define, extract, and structure data from semi-structured text files and logs.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/pattern-extractor", # Replace with your project's URL
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Text Processing",
        "Topic :: Utilities"
    ],
    python_requires='>=3.8',
    install_requires=get_requirements('requirements.txt'),
    entry_points={
        'console_scripts': [
            'pattern-extractor=pattern_extractor.main:cli',
        ],
    },
    include_package_data=True,
)
