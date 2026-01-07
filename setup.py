from setuptools import setup
import spritekit
setup(
    name='spritekit',
    version=spritekit.__version__,
    description='A wrapper for Wand tailored to composing sprite sheets.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='midtst0v',
    author_email='midtst0v@yahoo.com',
    packages=['spritekit'],
    install_requires=['wand>=0.6.12'],
    entry_points={
        'console_scripts' : [
            'spritekit=spritekit.__main__:main'
        ]
    }    
)