import argparse
from pathlib import Path
from spritekit import __version__
from .bank import Bank

'''Entry point.'''
def main():
    print('SpriteKit', __version__)
    # print(f'Created by', sk.__author__)

    parser = argparse.ArgumentParser(prog='spritekit', 
                                     description='Tool for creating sprite sheets')
    
    parser.add_argument('filename', help='path to a bank file')
    parser.add_argument('-v', '--verbose', action='store_true', help='display all console output')
    
    args = parser.parse_args()
    # [testing] IO logic for creating animations
    # this will be what bankparse runs when reading a bank file
    bank = Bank()
    if not Path(args.filename).exists():
        parser.exit(f'Path {args.filename} does not exist, aborting.')
        return

    bank.parse(args.filename)

    for anim in bank.get_names():
        print(f'[{anim[1:]}]')
        for p in bank[anim]:
            path = Path(p)                      # set the path
            # do the magic
            if path.exists():
                if path.is_dir():
                    for item in path.iterdir():
                        if args.verbose:
                            print(item.name)        # print items in path
            else:
                print(f'Path {p} does not exist.')

if __name__ == '__main__':
    main()