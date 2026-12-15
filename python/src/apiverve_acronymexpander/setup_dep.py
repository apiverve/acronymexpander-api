from setuptools import setup, find_packages

setup(
    name='apiverve_acronymexpander',
    version='1.2.8',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'requests',
        'setuptools'
    ],
    description='Acronym Expander resolves acronyms and abbreviations into their full meanings, each with a category and a short description. Submit any short term up to 20 characters to get up to five meanings, most common first, from a dataset of about 67,000 acronyms built from open encyclopedic reference data, the US National Library of Medicine and US government lists.',
    author='APIVerve',
    author_email='hello@apiverve.com',
    url='https://apiverve.com/marketplace/acronymexpander?utm_source=pypi&utm_medium=referral&utm_content=homepage',
    classifiers=[
        'Programming Language :: Python :: 3',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)
