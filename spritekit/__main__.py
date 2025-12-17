import sys
from pathlib import Path
def main():
    '''Entry point'''
    path_in = sys.argv[1]
    
    path = Path(path_in)
    
    if Path.exists(path_in):
        for item in path.iterdir():
            if item.is_dir():               # print subdirectory name
                anim = Path(f'{item.as_posix()}')
                print(f'[{item.name}]:')
                for i in anim.iterdir():    # list inner contents
                    print(f'* {i.as_posix()}')
            else:
                print(item.as_posix())

if __name__ == '__main__':
    main()