from setuptools import setup, find_packages

setup(
    name='YunusMSA',
    version='0.1.0',
    description='Çoklu Dizi Hizalaması (MSA) aracı',
    author='Yunus Aydoğdu',
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        'numpy', # Matris ve dizi işlemleri için gerekecek
    ],
)
