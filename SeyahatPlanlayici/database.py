from pymongo import MongoClient

class Database:
    def __init__(self):
        self.client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
        self.client.admin.command('ping')
        self.db = self.client['seyahat_db']
        self.collection_olustur()
        self.cities = self.db['cities']
        self.travel_plans = self.db['travel_plans']
        self.sehirleri_ekle()

    def collection_olustur(self):
        for name in ('cities', 'travel_plans'):
            if name not in self.db.list_collection_names():
                self.db.create_collection(name)

    def sehirleri_ekle(self):
        sehirler = [('Kütahya',39.42,29.98), ('İstanbul',41.01,28.98), ('Ankara',39.93,32.86), ('İzmir',38.42,27.14), ('Bursa',40.19,29.06), ('Antalya',36.90,30.70)]
        for name, lat, lon in sehirler:
            if self.cities.find_one({'name': name}) is None:
                self.cities.insert_one({'name':name,'latitude':lat,'longitude':lon})

    def sehirleri_getir(self):
        return list(self.cities.find().sort('name',1))

    def sehir_getir(self, sehir_id):
        return self.cities.find_one({'_id':sehir_id})

    def plan_ekle(self, plan):
        return self.travel_plans.insert_one(plan)

    def planlari_getir(self):
        return list(self.travel_plans.find())

    def plan_guncelle(self, plan_id, plan):
        return self.travel_plans.update_one({'_id':plan_id},{'$set':plan})

    def plan_sil(self, plan_id):
        return self.travel_plans.delete_one({'_id':plan_id})
