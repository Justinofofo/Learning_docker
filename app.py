from pymongo import MongoClient

# O nome do container MongoDB é o "endereço"
client = MongoClient("mongodb://admin:senha123@nome-do-teu-mongo:27017/")

db = client["minha_base"]
coleccao = db["teste"]

# Inserir um documento
coleccao.insert_one({"mensagem": "olá container!"})

# Ler de volta
doc = coleccao.find_one()
print(doc["mensagem"])
