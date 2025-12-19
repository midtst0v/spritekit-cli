from setuptools import setup
from spritekit import __version__
setup(
    name='SpriteKit',
    version=__version__,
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