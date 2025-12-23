import os
from setuptools import find_packages, setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# allow setup.py to be run from any path
os.chdir(os.path.normpath(os.path.join(os.path.abspath(__file__), os.pardir)))

setup(
    name="django-mikoa",
    version="0.0.4",
    packages=find_packages(),
    include_package_data=True,
    author="Medson Naftali",
    author_email="medsonnaftal@gmail.com",
    description="Django app for Tanzania Regions and Districts",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/devmed/django-mikoa",
    project_urls={
        "Bug Tracker": "https://github.com/devmed/django-mikoa/issues",
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Framework :: Django",
        "Framework :: Django :: 4.2",
        "Framework :: Django :: 5.0",
        "Framework :: Django :: 5.1",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Intended Audience :: Developers",
    ],
    python_requires=">=3.10",
    install_requires=[
        "Django>=4.2",
    ],
    package_data={
        # And include any *.csv files found in the "mikoa" directory
        "mikoa": ["*.csv"],
    }
)