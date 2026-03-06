class HashTable:
    def __init__(self):
        self.size = 11
        self.slots = [None] * self.size
        self.data = [None] * self.size
    def put(self, key, data):
        hashvalue = hash(key, self.size)
        if self.slots[hashvalue] == None:
            self.slots[hashvalue] = key
            self.data[hashvalue] = data
        else:
            if self.slots[hashvalue] == key:
                self.data[hashvalue] = data  #更新数据
            else:
                nextslot = (hashvalue + 1) % self.size
                while self.slots[nextslot] != None and self.slots[nextslot] != key:
                    nextslot = (nextslot + 1) % self.size
                if self.slots[nextslot] == None:
                    self.slots[nextslot] = key
                    self.data[nextslot] = data
                else:
                    self.data[nextslot] = data  #更新数据
    def hashfunction(self, key, size):
        return key % size
    def rehash(self, oldhash, size):
        return (oldhash + 1) % size
    def get(self, key):
        startslot = self.hashfunction(key, self.size)
        data = None
        stop = False
        found = False
        position = startslot
        while self.slots[position] != None and not found and not stop:#如果当前位置的槽位不为空，并且还没有找到目标键，并且还没有回到起始槽位
            if self.slots[position] == key:
                found = True
                data = self.data[position]
            else:
                position = self.rehash(position, self.size)
                if position == startslot:
                    stop = True
        return data
    def __getitem__(self, key):
        return self.get(key)    
    def __setitem__(self, key, data):
        self.put(key, data) 
    