class father:
    def property(self):
        print("father's property")

    def business(self):
        print("father's business")

class son(father):
    def study(self):
        print("son is studying")

class daughter(father):
    def dance(self):
        print("daughter is dancing")

class grandchild(son,daughter):
    def gaming(self):
        print("grandchild is gaming")

g = grandchild()
g.property()
g.business()
g.study()
g.dance()
g.gaming()