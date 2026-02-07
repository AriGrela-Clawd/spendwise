from setuptools import setup, find_packages

setup(
    name="spendwise",
    version="1.0.0",
    description="Seguimiento de gastos personales con categorías y reportes mensuales",
    author="Jazmín",
    packages=find_packages(),
    entry_points={'console_scripts': ['spendwise=src.cli:main']},
    python_requires='>=3.8',
)
