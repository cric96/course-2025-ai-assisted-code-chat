"""
Modelli di dati per il sistema di gestione prenotazioni.

Questo modulo contiene le classi principali per rappresentare:
- Utenti del sistema
- Risorse prenotabili
- Prenotazioni
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Optional
import uuid


class ResourceType(Enum):
    """Tipi di risorse prenotabili."""
    MEETING_ROOM = "sala_riunioni"
    EQUIPMENT = "attrezzatura"
    VEHICLE = "veicolo"
    WORKSPACE = "postazione"


class ReservationStatus(Enum):
    """Stati possibili di una prenotazione."""
    PENDING = "in_attesa"
    CONFIRMED = "confermata"
    CANCELLED = "cancellata"
    COMPLETED = "completata"


@dataclass
class User:
    """Rappresenta un utente del sistema."""
    id: str
    name: str
    email: str
    phone: Optional[str] = None
    department: Optional[str] = None
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
        # Validazione email semplice
        if '@' not in self.email:
            raise ValueError(f"Email non valida: {self.email}")


@dataclass
class Resource:
    """Rappresenta una risorsa prenotabile."""
    id: str
    name: str
    resource_type: ResourceType
    capacity: int = 1
    location: Optional[str] = None
    description: Optional[str] = None
    is_active: bool = True
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
        if self.capacity < 1:
            raise ValueError("La capacità deve essere almeno 1")
    
    def __str__(self):
        return f"{self.name} ({self.resource_type.value}) - Capacità: {self.capacity}"


@dataclass
class Reservation:
    """Rappresenta una prenotazione di una risorsa."""
    id: str
    user_id: str
    resource_id: str
    start_time: datetime
    end_time: datetime
    status: ReservationStatus = ReservationStatus.PENDING
    purpose: Optional[str] = None
    notes: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
        self._validate_times()
    
    def _validate_times(self):
        """Valida che le date siano coerenti."""
        if self.start_time >= self.end_time:
            raise ValueError("La data di inizio deve essere precedente alla data di fine")
        
        if self.start_time < datetime.now() - timedelta(minutes=5):
            raise ValueError("Non puoi creare prenotazioni nel passato")
        
        # Verifica che la prenotazione non sia troppo lunga (max 8 ore)
        duration = self.end_time - self.start_time
        if duration > timedelta(hours=8):
            raise ValueError("La durata massima di una prenotazione è 8 ore")
    
    def duration(self) -> timedelta:
        """Calcola la durata della prenotazione."""
        return self.end_time - self.start_time
    
    def is_active(self) -> bool:
        """Verifica se la prenotazione è attiva (non cancellata o completata)."""
        return self.status not in [ReservationStatus.CANCELLED, ReservationStatus.COMPLETED]
    
    def overlaps_with(self, other: 'Reservation') -> bool:
        """Verifica se questa prenotazione si sovrappone con un'altra."""
        if self.resource_id != other.resource_id:
            return False
        
        return (self.start_time < other.end_time and 
                self.end_time > other.start_time)
    
    def __str__(self):
        return (f"Prenotazione {self.id[:8]} - "
                f"Dal {self.start_time.strftime('%Y-%m-%d %H:%M')} "
                f"al {self.end_time.strftime('%Y-%m-%d %H:%M')} - "
                f"Status: {self.status.value}")
