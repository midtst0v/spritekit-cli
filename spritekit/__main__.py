import argparse
from pathlib import Path
from spritekit import __version__, __author__
from .spritekit import Animation, Sheet
from .bank import Bank

'''Entry point.'''
def main():
    print('SpriteKit', __version__)
    print(f'Created by', __author__)

    parser = argparse.ArgumentParser(prog='spritekit', 
                                     description='Tool for creating sprite sheets')
    
    parser.add_argument('filename', help='path to a bank file')
    parser.add_argument('-v', '--verbose', action='store_true', help='display all console output')
    parser.add_argument('-l', '--lowres', action='store_true', help='limit colors and use 1-bit alpha')
    
    args = parser.parse_args()
    
    '''IO logic.'''

    if not Path(args.filename).exists():
        parser.exit(f'Path {args.filename} does not exist, aborting.')
        return
    
    bank = Bank()
    bank.parse(args.filename)

    sheet = Sheet()

    for anim in bank.get_names():
        active = sheet.add_anim(anim[1:])
        print(f'[{anim[1:]}]')  # print animation name
        
        for p in bank[anim]:
            # path is the absolute path of the parent of the bank file plus the path from the bank
            # i.e.: pointing to raycat/raycat.skx would get absolute 
            # paths from the relative paths defined in raycat.skx
            path = Path(args.filename).absolute().parent.joinpath(p)
            # do the magic
            if path.exists():
                if path.is_dir(): # if path points to directory
                    for item in path.iterdir():
                        active.add_path(item.absolute())
                        if args.verbose:
                            print(item.name)        # VERBOSE: print items in path
                else: # if path points to a file
                    active.add_path(path.absolute())
                    if args.verbose:
                        print(path.name)            # VERBOSE: print item path
                active.update()
            else:
                parser.exit(-1, f'{anim[1:]}: Path {p} not found!')
                return
    sheet.update()

    '''Write sheet to disk.'''
    outpath = Path(args.filename).absolute().parent.joinpath('sheet.png')
    try:
        f = open(outpath, 'wb')
        if args.lowres:
            process(sheet, 24, 8, 0)    # TODO: add flags for this
        sheet.save(f)
    except:     # failed to write to path
        parser.exit(-1, f'Could not write to path: {args.output}')
        return
    sheet.close()
    parser.exit(0, f'Sheet saved at {outpath}\n')

def process(sheet, colors: int, depth: int, alpha = -1):
    if alpha >= 0 and alpha <= 1:
        sheet.threshold(alpha, 'a')
    sheet.kmeans(colors)
    sheet.depth = depth

if __name__ == '__main__':
    main()