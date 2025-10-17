from kafka import KafkaProducer
import json
import time
import random
from faker import Faker

# Initialisation de la bibliothèque Faker pour générer de fausses données
fake = Faker()

# Création du producteur Kafka connecté à Redpanda (localhost:9092 par défaut mais dans ce cas, c'est 19092 car script Python tourne localement, Redpanda tourne dans Docker )
producer = KafkaProducer(
    bootstrap_servers="redpanda:9092",  # Adresse du broker Redpanda/Kafka extérieur 
    value_serializer=lambda v: json.dumps(v).encode('utf-8')  # Convertit les messages en JSON
)

# Fonction pour générer un ticket client aléatoire
def create_ticket():
    return {
        "ticket_id": fake.uuid4(),  # Identifiant unique du ticket
        "client_id": random.randint(1000, 9999),  # ID client fictif
        "created_at": fake.iso8601(),  # Date et heure ISO
        "request": fake.sentence(nb_words=6),  # Phrase simulant la demande du client
        "type": random.choice(["technique", "commercial", "administratif"]),  # Type de ticket
        "priority": random.choice(["faible", "moyenne", "haute"])  # Priorité du ticket
    }

# Envoi de 20 tickets aléatoires dans le topic client_tickets
for i in range(20):
    ticket = create_ticket()
    print(f"[{i+1}] Envoi du ticket : {ticket}")
    producer.send("client_tickets", value=ticket)
    time.sleep(1)  # Pause de 1 seconde pour simuler du temps réel

# S'assure que tous les messages ont bien été envoyés
producer.flush()
print("✅ Envoi terminé.")

