from setuptools import setup, find_packages

setup(
  name="snapshot",
  version="1.0.0",
  packages=find_packages(),
  install_requires=[
        "psutil",
    ],
  entry_points={
        "console_scripts": [
            "snapshot=snapshot.snap:main",
        ],
    },
)