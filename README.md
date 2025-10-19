# Level 1.1 - Sistema di Gestione Prenotazioni

Benvenuti al progetto di gestione prenotazioni! Questo è un sistema per gestire prenotazioni di risorse (sale riunioni, attrezzature, etc.) sviluppato per esercitarsi con GitHub Copilot.

## Struttura del Progetto

```
level-1.1/
├── src/                        # Codice sorgente
│   ├── __init__.py
│   ├── models.py              # Modelli di dati (Prenotazione, Risorsa, Utente)
│   ├── reservation_manager.py # Logica di gestione prenotazioni
│   ├── storage.py             # Persistenza dati (JSON)
│   └── main.py                # CLI per interagire con il sistema
├── test/                       # Test unitari
│   ├── __init__.py
│   └── test_reservations.py
├── requirements.txt            # Dipendenze del progetto
├── .gitignore
└── README.md
```

## 🚀 Installazione e Setup

### 1. Creare un ambiente virtuale (consigliato)

```bash
cd level-1.1

# Creare l'ambiente virtuale
python -m venv venv

# Attivare l'ambiente virtuale
# Su Linux/Mac:
source venv/bin/activate
# Su Windows:
# venv\Scripts\activate
```

### 2. Installare le dipendenze

```bash
pip install -r requirements.txt
```

### 3. Inizializzare i dati di esempio

```bash
python -m src.main init-demo
```

Questo comando crea:
- 3 utenti di esempio
- 5 risorse (sale riunioni, attrezzature, veicoli, postazioni)
- 2 prenotazioni di esempio per domani

## 📖 Come Usare il Sistema

### Comandi Disponibili

Il sistema si usa tramite linea di comando con la sintassi:
```bash
python -m src.main <comando> [opzioni]
```

### Esempi Pratici

#### Vedere le statistiche del sistema
```bash
python -m src.main stats
```

#### Listare tutte le risorse
```bash
python -m src.main list-resources
```

#### Listare risorse di un tipo specifico
```bash
python -m src.main list-resources --type sala_riunioni
# Altri tipi: attrezzatura, veicolo, postazione
```

#### Vedere tutte le prenotazioni
```bash
python -m src.main list-reservations
```

#### Creare una nuova prenotazione
```bash
python -m src.main create-reservation <USER_ID> <RESOURCE_ID> "2025-10-25 09:00:00" "2025-10-25 11:00:00" --purpose "Riunione team"
```

**Esempio concreto: Prima lista gli ID, poi crea la prenotazione**
```bash
python -m src.main list-resources
python -m src.main list-reservations  # per vedere gli ID utente
```

#### Cancellare una prenotazione
```bash
python -m src.main cancel-reservation <RESERVATION_ID>
```

#### Verificare disponibilità di una risorsa
```bash
python -m src.main check-availability <RESOURCE_ID> "2025-10-25"
python -m src.main check-availability <RESOURCE_ID> "2025-10-25" --duration 2
```

## 🧪 Eseguire i Test

### Eseguire tutti i test
```bash
pytest test/ -v
```

### Eseguire test con coverage
```bash
pytest test/ -v --cov=src --cov-report=html
```

## 📊 Workflow Tipico

```bash
# 1. Inizializza i dati di esempio (solo la prima volta)
python -m src.main init-demo

# 2. Vedi le statistiche iniziali
python -m src.main stats

# 3. Esplora le risorse disponibili
python -m src.main list-resources

# 4. Verifica la disponibilità di una sala per domani
python -m src.main check-availability <RESOURCE_ID> "2025-10-20"

# 5. Crea una prenotazione
python -m src.main create-reservation <USER_ID> <RESOURCE_ID> "2025-10-20 10:00:00" "2025-10-20 12:00:00" --purpose "Workshop"
```

---

## 🎓 Task di Apprendimento con GitHub Copilot

### Task 1: Esplorazione del Codice
Apri `src/models.py` e usa **Ctrl+I** (Inline Chat) per chiedere:
- "Spiega cosa fa questa classe"
- "Come funziona la validazione delle date?"

### Task 2: Implementare Nuove Feature (Multi-turn Chat)

#### Sistema di Notifiche
1. "Voglio aggiungere un sistema di notifiche per le prenotazioni"
2. "Implementa una classe NotificationManager"

#### Sistema di Cancellazione con Penalità
1. "Voglio implementare una politica di cancellazione con penalità"
2. "Le cancellazioni entro 24h dovrebbero avere una penalità del 50%"

#### Statistiche e Report
1. "Crea una classe ReportGenerator per statistiche"
2. "Implementa un metodo per ottenere le risorse più prenotate"

### Task 3: Refactoring
- Usa Inline Chat: "Migliora la gestione degli errori con eccezioni personalizzate"
- "Aggiungi type hints completi a questa funzione"
- "Genera una docstring dettagliata in formato Google Style"

### Task 4: Testing Avanzato
- Seleziona una funzione: "Genera test unitari per questa funzione"
- "Aggiungi test per i casi limite ed edge cases"
- "Crea fixtures pytest per gli oggetti Utente e Risorsa"

### Task 5: CLI Migliorata
- "Aggiungi un menu interattivo con rich o questionary"
- "Implementa autocompletamento per i comandi"
- "Aggiungi colori e formattazione"

### Task 6: Validazione
- "Aggiungi validazione con pydantic per i modelli"
- "Implementa controlli per evitare doppie prenotazioni"
- "Aggiungi limiti di prenotazione per utente (max 3 contemporanee)"

### Task 7: Performance
- "Come posso ottimizzare la ricerca di prenotazioni disponibili?"
- "Implementa un sistema di cache per le query frequenti"

### Task 8: Database Migration
- "Voglio migrare da JSON a SQLite. Come dovrei procedere?"
- "Crea lo schema del database per le prenotazioni"

### Task 9: API REST
- "Crea un'API REST con FastAPI per questo sistema"
- "Implementa gli endpoint CRUD per le prenotazioni"

### Task 10: Code Review
- "Questa funzione segue le best practices Python?"
- "Ci sono potenziali bug in questo codice?"

---

## 🔧 Risoluzione Problemi

### ImportError o ModuleNotFoundError
Assicurati di:
1. Essere nella directory `level-1.1`
2. Usare `python -m src.main` invece di `python src/main.py`
3. Aver installato le dipendenze: `pip install -r requirements.txt`

### Pytest non trova i moduli
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
pytest test/ -v
```

## 📋 Comandi CLI - Riferimento Rapido

| Comando | Esempio |
|---------|---------|
| `init-demo` | `python -m src.main init-demo` |
| `stats` | `python -m src.main stats` |
| `list-resources` | `python -m src.main list-resources` |
| `list-reservations` | `python -m src.main list-reservations` |
| `create-reservation` | `python -m src.main create-reservation USER_ID RES_ID "2025-10-25 09:00:00" "2025-10-25 11:00:00"` |
| `cancel-reservation` | `python -m src.main cancel-reservation RSV_ID` |
| `check-availability` | `python -m src.main check-availability RES_ID "2025-10-25"` |

## 💡 Tips per Usare Copilot

1. **Sii Specifico**: Invece di "migliora questo codice", chiedi "aggiungi validazione degli input"
2. **Iterativo**: Affina la richiesta in base alle risposte
3. **Contesto**: Fornisci contesto nelle domande
4. **Combina Strumenti**: Usa sia Inline Chat (Ctrl+I) che la Chat
5. **Code Review**: Chiedi sempre a Copilot di revisionare il codice generato

## 🏆 Sfide Extra

- Implementa un sistema di ricorrenza per prenotazioni settimanali
- Aggiungi supporto multi-tenant con isolamento dati
- Crea un dashboard web con visualizzazioni delle prenotazioni
- Implementa notifiche via email/SMS reali

## 📚 Risorse

- [Documentazione GitHub Copilot](https://docs.github.com/en/copilot)
- [Best Practices Python](https://peps.python.org/pep-0008/)
- [Testing in Python](https://docs.pytest.org/)

Buon divertimento con GitHub Copilot! 🚀
