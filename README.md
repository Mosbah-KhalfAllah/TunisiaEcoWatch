e# 📡 TunisiaEcoWatch

> Système intelligent de surveillance et de prédiction économique pour la Tunisie, propulsé par l'IA.

TunisiaEcoWatch agrège en temps réel des données macroéconomiques (taux de change, inflation, PIB, chômage), les analyse via des modèles d'IA, et génère des prédictions et alertes pour anticiper les tendances économiques tunisiennes.

---

## ✨ Fonctionnalités

- 📊 **Tableau de bord** — KPIs économiques en temps réel (USD/TND, inflation, PIB, chômage)
- 🤖 **Prédictions IA** — Séries temporelles avec Prophet + analyse de sentiment multilingue
- 📰 **Actualités économiques** — Agrégation et scoring de sentiment des news
- 🚨 **Alertes intelligentes** — Détection automatique de patterns et signaux de risque
- 🌐 **Mode démo** — Fonctionne sans clés API avec des données réalistes

---

## 🛠️ Stack Technique

| Couche | Technologies |
|--------|-------------|
| **Backend** | Python 3.11, Django 4.2, Django REST Framework |
| **Frontend** | Next.js 14, TypeScript, Tailwind CSS, Recharts |
| **IA / ML** | Prophet (Meta), HuggingFace Transformers |
| **Données** | yfinance, World Bank API, NewsAPI, pytrends |
| **State** | TanStack Query v5, Axios |

---

## 🚀 Démarrage Rapide

### Prérequis

- Python 3.10+
- Node.js 18+

### 1. Backend Django

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements-minimal.txt
cp .env.example .env           # puis éditez .env avec vos clés
python manage.py migrate
python manage.py runserver 8000
```

### 2. Frontend Next.js

```bash
cd frontend
npm install
npm run dev
```

Ouvrez **http://localhost:3000**

> **Raccourci Windows** : double-cliquez sur `start_backend.bat` et `start_frontend.bat` à la racine.

---

## 🔑 Configuration des Clés API

Copiez `backend/.env.example` → `backend/.env` et renseignez les variables :

| Variable | Obtenir sur | Limite gratuite |
|----------|-------------|-----------------|
| `NEWS_API_KEY` | [newsapi.org](https://newsapi.org) | 100 req/jour |
| `META_ACCESS_TOKEN` | [developers.facebook.com](https://developers.facebook.com) | Tier gratuit |
| `HUGGINGFACE_API_KEY` | [huggingface.co](https://huggingface.co/settings/tokens) | Illimité |
| `ALPHA_VANTAGE_KEY` | [alphavantage.co](https://www.alphavantage.co/support/#api-key) | 25 req/jour |

> Sans clés API, le système bascule automatiquement sur des données de démonstration réalistes.

---

## 🏗️ Architecture

```
TunisiaEcoWatch/
├── backend/                        # Django REST API
│   ├── apps/
│   │   ├── economic_data/          # Collecte : BCT, World Bank, NewsAPI, yfinance
│   │   ├── ai_engine/              # Prédictions Prophet + sentiment HuggingFace
│   │   ├── dashboard/              # Endpoints agrégés pour le dashboard
│   │   └── alerts/                 # Moteur de détection d'alertes
│   ├── config/                     # Settings, URLs, WSGI
│   ├── .env.example
│   └── requirements-minimal.txt
│
└── frontend/                       # Next.js 14 + TypeScript
    ├── app/
    │   ├── dashboard/              # Tableau de bord principal
    │   ├── predictions/            # Visualisation des prédictions IA
    │   ├── actualites/             # Fil d'actualités économiques
    │   └── alertes/                # Centre d'alertes & signaux
    ├── components/
    │   ├── charts/                 # TauxChangeChart, RadarRisque, TendancesChart
    │   ├── dashboard/              # Sidebar, TopBar, KPICard, ScoreRisqueCard
    │   └── ui/                     # Card, Badge, Skeleton
    ├── hooks/                      # useApi (TanStack Query)
    └── lib/                        # Client API, utilitaires
```

---

## 🤖 Modèles IA

| Modèle | Usage |
|--------|-------|
| [Prophet (Meta)](https://facebook.github.io/prophet/) | Prédiction de séries temporelles économiques (fallback : régression linéaire) |
| [cardiffnlp/twitter-xlm-roberta-base-sentiment](https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment) | Analyse de sentiment multilingue FR/AR/EN (fallback : mots-clés) |
| Corrélation Engine (custom) | Détection de patterns & génération d'alertes |

---

## 📊 Sources de Données

| Source | Données |
|--------|---------|
| **BCT / Yahoo Finance** | Taux de change USD/TND |
| **World Bank API** | Inflation, chômage, PIB |
| **NewsAPI** | Actualités économiques |
| **Google Trends (pytrends)** | Tendances de recherche |
| **INS Tunisie** | Statistiques officielles |

---

## 📁 Variables d'Environnement

| Variable | Description | Défaut |
|----------|-------------|--------|
| `SECRET_KEY` | Clé secrète Django | — |
| `DEBUG` | Mode debug | `True` |
| `ALLOWED_HOSTS` | Hôtes autorisés | `localhost,127.0.0.1` |
| `CORS_ALLOWED_ORIGINS` | Origines CORS | `http://localhost:3000` |
| `DATABASE_URL` | URL base de données | `sqlite:///db.sqlite3` |

---

## 🤝 Contribution

1. Forkez le dépôt
2. Créez une branche : `git checkout -b feature/ma-fonctionnalite`
3. Commitez : `git commit -m "feat: description"`
4. Pushez : `git push origin feature/ma-fonctionnalite`
5. Ouvrez une Pull Request
=======
# TunisiaEcoWatch
>>>>>>> c9f10d2ca2ae95be847deb6793c0fc41c4c057c5
"# -TunisiaEcoWatch" 
