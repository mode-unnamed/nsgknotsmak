class SmartList(list):
    def __getitem__(self, index):
        if isinstance(index, int) and index < 0:
            forward_index = -index -1
            if forward_index >= len(self):
                raise IndexError('list index out of range')
            return super().__getitem__(forward_index)
        return super().__getitem__(index)
SmartList == SmartList([10,20,30])
print(SmartList[0])
print(SmartList[-1])
print(SmartList[-2])