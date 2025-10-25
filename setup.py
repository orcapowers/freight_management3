from setuptools import setup, find_packages

with open("README.md") as f:
    long_description = f.read()

setup(
    name="freight_management",
    version="0.1.0",
    description="Freight & logistics workflow for ERPNext",
    author="Orca Powers",
    author_email="support@orcapowers.example",
    license="MIT",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=[],
)
