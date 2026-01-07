class Bank:
    '''Banks store relative paths to animation frames.'''
    def __init__(self):
        self._bank = []
        self._data = dict()
        self._names = []
    
    def parse(self, filename: str):
        '''Parse a bank file.'''
        paths = []
        try:
            f = open(filename, 'r')
        except:
            return []
        
        self._bank = f.readlines()
        f.close()
        if self._bank:
            for line in self._bank:
                if '@' in line:     # parse anim name (just a delimiter right now)
                    paths.clear()
                    self._data.update({ line.strip() : list() })
                    self._data.get(line)
                else:               # get dirs in current anim, raising exception if line blank
                    this_path = self._data.get(self.get_names()[ len(self._names)-1 ])
                    assert line.strip() != '', f'Malformed bank: {filename} (invalid path entry)'
                    this_path.append(line.strip())
            return self._data
        else:                       # handle empty bank
            print(f'[{filename}]: bank empty, nothing to do!')
            return []
    
    def get_names(self):
        '''Get a list of the names of defined animations in the bank.'''
        self._names = list(self._data.keys())
        return self._names

    def __getitem__(self, name: str):
        return self._data.get(name)