# app/model.py
class PatentModel:
    def __init__(self):
        self.link = ""
        self.source = ""
        self.patent_info = ""

    def set_link(self, link):
        self.link = link

    def set_source(self, source):
        self.source = source

    def set_info(self, info):
        self.patent_info = info
