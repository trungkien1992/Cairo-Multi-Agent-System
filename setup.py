#!/usr/bin/env python3

from setuptools import setup, find_packages
import os

# Read README file
readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
with open(readme_path, 'r', encoding='utf-8') as f:
    long_description = f.read()

# Read requirements
requirements_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
with open(requirements_path, 'r', encoding='utf-8') as f:
    requirements = [
        line.strip() 
        for line in f.readlines() 
        if line.strip() and not line.startswith('#') and not line.startswith('-')
    ]

setup(
    name='cairo-multi-agent-system',
    version='1.0.0',
    author='Cairo Multi-Agent System Contributors',
    author_email='contributors@cairo-mas.dev',
    description='A specialized multi-agent system for Cairo smart contract development and security analysis',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/trungkien1992/Cairo-Multi-Agent-System',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Security',
        'Topic :: Software Development :: Code Generators',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    python_requires='>=3.8',
    install_requires=requirements,
    extras_require={
        'dev': [
            'pytest>=6.0.0',
            'pytest-asyncio>=0.18.0',
            'black>=22.0.0',
            'isort>=5.0.0',
            'flake8>=4.0.0',
        ],
        'starknet': [
            'starknet-py>=0.15.0',
            'cairo-lang>=0.10.0',
        ],
    },
    entry_points={
        'console_scripts': [
            'cairo-mas=cairo_mas.cli:main',
        ],
    },
    include_package_data=True,
    package_data={
        'cairo_mas': [
            'docs/commands/*.md',
            'examples/*.py',
        ],
    },
    keywords=[
        'cairo', 'starknet', 'smart-contracts', 'security', 'multi-agent', 
        'blockchain', 'analysis', 'development', 'umas'
    ],
    project_urls={
        'Bug Reports': 'https://github.com/trungkien1992/Cairo-Multi-Agent-System/issues',
        'Source': 'https://github.com/trungkien1992/Cairo-Multi-Agent-System',
        'Documentation': 'https://cairo-mas.readthedocs.io/',
    },
)