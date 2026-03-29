import configparser
from pymongo import MongoClient
class db():
    def __init__(self):
        self.connection = None

    def configDataParser(self):
        Config = configparser.ConfigParser()
        Config.read("/Users/ritikjain/Documents/FastAPI Projects/notesApp/config/config.ini")
        return Config


    def dbConnection(self):
            config = self.configDataParser()
            MONGODB_Link = config.get('Monodb_config', 'MONGODB_Link')
            print(MONGODB_Link)
            try:
                self.connection = MongoClient(MONGODB_Link)
            except Exception as e:
                print("Error",e)    
            return self.connection