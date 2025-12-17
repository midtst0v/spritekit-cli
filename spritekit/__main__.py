import sys
import spritekit as sk
from pathlib import Path

def main():
    '''Entry point.'''
    path_in = sys.argv[1]
    
    # [testing] IO logic for adding animation frames
    path = Path(path_in)

    if Path.exists(path_in):
        for item in path.iterdir():
            if item.is_dir():               # print subdirectory name
                anim = Path(f'{item.as_posix()}')
                print(anim.name)
                for i in anim.iterdir():    # print contents
                    print(i.name)
            else:
                print(item.as_posix())

if __name__ == '__main__':
    main()