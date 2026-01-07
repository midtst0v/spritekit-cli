'''
SpriteKit's module, providing Animation and Sheet classes.
'''

import os
from wand.image import Image

class Animation(Image):
    '''
    A set of frames represented as a row in a Sheet.
    '''

    def __init__(self, name):
        Image.__init__(self)
        self.name = name
        self.paths = []

    def add_paths(self, *paths: str):       # TODO: rework to use pathlib
        '''Add path(s) and update strip.'''
        for path in paths:
            if os.path.exists(path):
                if os.path.isdir(path):             # path points to directory
                    sep = ''
                    for f in os.listdir(path):
                        if os.sep not in path[-1]:
                            sep = os.sep
                        self.paths.append(f'{path}{sep}{f}')
                else:                               # path points to file
                    self.paths.append(path)
                self.update()
            else:
                print(f'Path {path} does not exist!')
                break

    def del_path(self, idx: int):
        '''Pop a path off the list and update the strip.'''
        frame = self.paths.pop(idx)
        self.update()
        return frame
    
    def update(self):
        '''Update the animation's stack and sort frame paths.
        Clears the strip before sorting.'''
        self.clear()
        self.paths.sort()
        for path in self.paths:
            with Image(filename = path) as frame:
                self.image_add(frame)
            print(f'\t* {path}')

    def get_strip(self):
        '''Get a strip from frames resident in the stack. If the animation has no frames, returns the animation itself.'''
        if self.iterator_length() > 0:
            strip = self.clone()
            strip.concat()
            return strip
        else:
            print(f'Animation {self.name} has no frames.')
            return self

    def get_frames(self):
        '''Get the sequence of images on the stack.'''
        frames = []
        for img in range(len(self)):
            frames.append(self.get_frame(img))
        return frames
    
    def get_frame(self, idx):
        '''Pull a frame off the stack.'''
        self.iterator_set(idx)
        img = self.image_get()
        self.iterator_reset()
        return img

    def __str__(self):
        '''String representation of the animation.'''
        return f'{self.name}\t({len(self)} frames)'

    def __len__(self):
        '''Get the number of frames in the animation.'''
        return self.iterator_length()

class Sheet(Image):
    '''
    Stores a set of animations to be conveniently packed (concatenated) into a single image.
    '''
    def __init__(self, *anims: Animation, strip_blank = '#00000000'):
        Image.__init__(self)
        self.anims = [*anims] or []
        self.stripblank = strip_blank
    
    def update(self):
        '''
        Bulk update on the entire sheet and its animations (strips).  
        Just wraps `update_rows()` and `update_sheet()` into one method.
        '''
        self.update_rows()
        self.update_sheet()
        return self.anims
    
    def update_rows(self):
        '''Update the sheet's rows with new animations. 
        If clear is true, old data is destroyed before updating.'''
        self.clear()
        for anim in self.anims:
            if anim:
                self.image_add(anim.get_strip())
                self.background_color = self.stripblank
        return self.anims

    def update_sheet(self):
        '''Bake each row into the sheet.'''
        self.iterator_reset()
        self.concat(True)
        return self.anims
    
    def add_anim(self, name: str):
        '''Add a new animation to the list.'''
        newAnim = Animation(name)
        self.anims.append(newAnim)
        return newAnim

    def remove_anim(self, name):
        '''Remove an animation from the list.'''
        for anim in self.anims:
            if anim.name == name:
                self.anims.remove(anim)

    def get_anims(self):
        '''Get the list of animations within the sheet.'''
        return self.anims

    def get_names(self):
        '''Get a list of all resident animations' names.'''
        names = []
        for anim in self.anims:
            names += anim.name
        return names

    def __str__(self):
        '''String representation of the sheet.'''
        names = ''
        for anim in self.anims:
            names += f'{str(anim)}\n'
        return names
    
    def __getitem__(self, idx: int):
        '''Get an animation from the sheet.'''
        return self.anims[idx]

    def __len__(self):
        '''Get the number of animations in the sheet.'''
        return len(self.anims)