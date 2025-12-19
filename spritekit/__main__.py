import sys
import argparse
import spritekit as sk
from pathlib import Path
from spritekit.bank import Bank

'''Entry point.'''
def main():
    print('SpriteKit', sk.__version__)
    print(f'Created by', sk.__author__)

    parser = argparse.ArgumentParser(prog='spritekit', description='Tool for creating sprite sheets')
    parser.add_argument('filename', help='path to a bank file')
    parser.add_argument('-v', '--verbose', help='run SpriteKit in verbose mode')
    args = parser.parse_args()

    # [testing] IO logic for creating animations
    # this will be what bankparse runs when reading a bank file
    bank = Bank()
    if not Path(args.filename).exists():
        parser.exit('Specified bank file does not exist!')
        return

    bank.parse(args.filename)

    for anim in bank.get_names():
        print(f'[{anim}]')
        for p in bank[anim]:
            path = Path(p)                  # set the path
            if path.is_dir():
                for item in path.iterdir():
                    print(item.name)        # print item in path

if __name__ == '__main__':
    main()