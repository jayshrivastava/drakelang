from setuptools import find_packages, setup


setup(
    name="drakelang",
    version="0.1.0",
    description="A tiny Drake-inspired programming language implemented with TatSu.",
    packages=find_packages("."),
    install_requires=["TatSu>=5.8,<6"],
    include_package_data=True,
    package_data={
        "drakelang": ["grammar.ebnf", "drake_face_ascii.txt", "drake_small_ascii.txt"]
    },
)
