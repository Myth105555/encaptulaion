class sun :
    __privat=27
    def __privatemech(self):
        print("I am inside class ")
    def hello(self):
        print("variable value",sun.__privat)
foo= sun()
foo.hello()
