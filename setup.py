from setuptools import setup
import spritekit as sk
setup(
    name='SpriteKit',
    version=sk.__version__,
    author='midtst0v',
    author_email='midtst0v@yahoo.com',
    packages=['spritekit'],
    install_requires=['wand>=0.6.12'],
    entry_points={
        'console_scripts' : [
            'spritekit=spritekit.__main__'
        ]
    }    
)