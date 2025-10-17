markdown
# 🚀 Projet de Traitement de Données en Temps Réel

## 📋 Description
Ce projet implémente une architecture complète de traitement de données en temps réel utilisant **Redpanda** (alternative à Kafka), **Apache Spark** pour le traitement distribué, et **Docker** pour la conteneurisation. Le système permet de générer, traiter et analyser des tickets clients en flux continu.

## 🏗️ Architecture du Projet

### Diagramme d'Architecture
SQL Server (On-Premise) → Redpanda → Spark Streaming → Analytics
↓
AWS Cloud (Redshift, S3, Lambda, Slack)

text

### Composants Principaux
- **Redpanda** : Broker de messages haute performance
- **Apache Spark** : Traitement distribué des données
- **Python Producers** : Génération de données de test
- **Docker** : Conteneurisation de l'ensemble
- **AWS Services** : Stockage et analytics cloud

## 🛠️ Installation et Démarrage

### Prérequis
- Docker et Docker Compose
- Python 3.10+
- Java 11 (pour Spark)

### Démarrage Rapide
```bash
# Cloner le projet
git clone <votre-repo>
cd <project-directory>

# Lancer tous les services
docker-compose up -d
Services Déployés
redpanda: Broker de messages sur le port 19092

redpanda-console: Interface web sur le port 8080

producer: Générateur de tickets clients

spark_consumer: Traitement Spark en streaming

📁 Structure des Fichiers
text
├── docker-compose.yml          # Orchestration des services
├── producer.Dockerfile         # Image du producteur
├── consumer.Dockerfile         # Image Spark
├── Ticket.py                   # Générateur de données
├── spark_traitement.py         # Traitement Spark
├── requirements.txt            # Dépendances Python
└── README.md
🔧 Configuration
Variables d'Environnement
Les services sont pré-configurés dans le docker-compose. Aucune configuration supplémentaire n'est nécessaire pour le développement local.

Ports Exposés
Redpanda Console: http://localhost:8080

Redpanda Broker: localhost:19092

Schema Registry: localhost:18081

🎯 Utilisation
Génération de Données
Le service producer génère automatiquement 20 tickets clients avec des données réalistes :

ID ticket unique

ID client

Date et heure

Description de la demande

Type (technique, commercial, administratif)

Priorité (faible, moyenne, haute)

Traitement en Temps Réel
Spark Streaming consomme les messages et effectue :

Parsing des données JSON

Agrégation par type de ticket

Affichage en temps réel dans la console

Monitoring
Accédez à la console Redpanda sur http://localhost:8080 pour :

Visualiser les topics et messages

Monitorer les performances

Debugger le flux de données

📊 Format des Données
Structure d'un Ticket
json
{
  "ticket_id": "uuid-unique",
  "client_id": 1234,
  "created_at": "2024-01-01T10:30:00",
  "request": "Description de la demande client",
  "type": "technique",
  "priority": "moyenne"
}
Topics Kafka
client_tickets : Tickets clients en temps réel

🔍 Traitement Spark
Fonctionnalités Implémentées
Lecture continue depuis Kafka/Redpanda

Désérialisation JSON avec schéma strict

Agrégation par type de ticket

Sortie console avec checkpointing

Commandes Spark
bash
# Lancer manuellement le traitement Spark
spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 spark_traitement.py
🐛 Dépannage
Problèmes Courants
Redpanda ne démarre pas

bash
docker-compose down
docker-compose up -d redpanda
Spark ne consomme pas les messages

Vérifier la connectivité réseau entre conteneurs

Confirmer que le topic client_tickets existe

Vérifier les logs Spark : docker-compose logs spark_consumer

Problèmes de mémoire

Augmenter les ressources Docker

Ajuster la configuration Spark dans consumer.Dockerfile

Logs et Debugging
bash
# Voir tous les logs
docker-compose logs -f

# Logs spécifiques à un service
docker-compose logs spark_consumer
docker-compose logs producer
📈 Scaling et Production
Pour la Production
Configurer la persistance Redpanda

Ajuster les ressources mémoire/CPU

Mettre en place le monitoring CloudWatch

Configurer les sauvegardes S3

Sécuriser avec SSL/TLS

Estimation des Coûts AWS
Service	Coût Mensuel Estimé
Redpanda (EC2)	$50-150
S3 (1To)	$23
Redshift	$300
Lambda	$1
Total	~$375-475
