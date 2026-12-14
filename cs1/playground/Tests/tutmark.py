import requests

class GradeFlow:
    def __init__(self):
        self.session = requests.Session()
        self.url = "https://gradeflow.co.za/login"

    def check_site(self):
        response = self.session.get(self.url)
        print("Status:", response.status_code)
        print(response.url)
        print(response.text[:1000])


gradeflow = GradeFlow()
gradeflow.check_site()

class TutMarks:
    def __init__(self):
        self.tut = {}

    def addmark(self, name, mark):
        if name in self.tut:
            self.tut[name].append(mark)
        else:
            self.tut[name] = [mark]

    def avgMark(self, name):
        if name not in self.tut:
            return 0
        
        counter = len(self.tut[name])
        
        if counter <= 2:
            drop_count = 0
        elif counter == 3:
            drop_count = 1
        else:
            drop_count = 2

        counter = counter - drop_count

        total = (sorted(self.tut[name]))[drop_count:]

        if counter == 0:
            return 0

        return sum(total)/counter

    def removeModule(self, name):
        del self.tut[name]

    def getMarks(self, name):
        return self.tut[name]

    def renameModule(self, old, new):
        self.tut[new] = self.tut[old]
        del self.tut[old]

    def showAll(self):
        return self.tut            
     