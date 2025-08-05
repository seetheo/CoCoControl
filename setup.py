from setuptools import setup, find_packages

setup(
    name='CoCoControl',
    version='0.1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'python-sh',
        'pytest',
        # Add other dependencies here
    ],
    entry_points={
        'console_scripts': [
            'cococontrol=cococontrol.orchestrator:create_orchestrator'
        ]
    }
)
