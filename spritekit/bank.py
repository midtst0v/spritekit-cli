class Bank:
    def __init__(self):
        self._data = dict()
        self._names = []
    
    def parse(self, filename: str):
        '''Parse a bank file.'''
        paths = []
        try:
            f = open(filename, 'r')
            for line in f.readlines():
                if '@' in line:
                    paths.clear()
                    self._data.update({ line.strip() : list() })
                    self._data.get(line)
                else:
                    self._data.get(self.get_names()[ len(self._names)-1 ]).append(line.strip())
            return self._data
        except:
            return []
    
    def get_names(self):
        '''Get a list of the names of defined animations in the bank.'''
        self._names = list(self._data.keys())
        return self._names

    def __getitem__(self, name: str):
        return self._data.get(name)