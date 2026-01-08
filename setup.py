from setuptools import setup, find_packages

setup(
    name="polymarket-scanner",
    version="0.1.0",
    description="Daemon service for monitoring Polymarket wallet activity",
    author="Alex",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        "py-clob-client>=0.1.0",
        "redis[asyncio]>=5.0.0",
        "pydantic>=2.0.0",
        "pydantic-settings>=2.0.0",
        "PyYAML>=6.0",
        "httpx>=0.24.0",
        "python-dateutil>=2.8.0",
        "aiofiles>=23.0.0",
        "structlog>=23.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-mock>=3.11.0",
            "black>=23.0.0",
            "mypy>=1.5.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "polymarket-scanner=polymarket_scanner.__main__:main",
        ],
    },
)
