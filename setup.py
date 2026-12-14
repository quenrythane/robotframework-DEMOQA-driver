from setuptools import setup, find_packages

setup(
    name='robotframework-DEMOQA-driver',
    version='2.0.0',
    packages=find_packages(include=['DemoQADriver', 'DemoQADriver.*']),
    install_requires=[
        'robotframework>=7.0',
    ],
    # Install only the engine you use: pip install .[selenium] or .[playwright]
    extras_require={
        'selenium': ['robotframework-seleniumlibrary'],
        'playwright': ['robotframework-browser'],
    },
    author='Artur Ziółkowksi',
    author_email='artur.k.ziolkowski@gmail.com',
    description="UI driver to support demoqa.com on Selenium or Playwright",
    python_requires=">=3.8",
    include_package_data=True
)
