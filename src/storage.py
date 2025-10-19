"""
Modulo per la persistenza dei dati in formato JSON.

Gestisce il salvataggio e il caricamento di utenti, risorse e prenotazioni.
"""

import json
from datetime import datetime
from typing import List, Dict, Any
from pathlib import Path
from .models import User, Resource, Reservation, ResourceType, ReservationStatus


class JsonStorage:
    """Gestisce la persistenza dei dati in formato JSON."""
    
    def __init__(self, data_file: str = "reservations_data.json"):
        self.data_file = Path(data_file)
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Crea il file di dati se non esiste."""
        if not self.data_file.exists():
            self._save_data({"users": [], "resources": [], "reservations": []})
    
    def _save_data(self, data: Dict[str, List]):
        """Salva i dati nel file JSON."""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
    
    def _load_data(self) -> Dict[str, List]:
        """Carica i dati dal file JSON."""
        with open(self.data_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    # === Serializzazione ===
    
    def _user_to_dict(self, user: User) -> Dict[str, Any]:
        """Converte un User in dizionario."""
        return {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "phone": user.phone,
            "department": user.department
        }
    
    def _dict_to_user(self, data: Dict[str, Any]) -> User:
        """Converte un dizionario in User."""
        return User(**data)
    
    def _resource_to_dict(self, resource: Resource) -> Dict[str, Any]:
        """Converte una Resource in dizionario."""
        return {
            "id": resource.id,
            "name": resource.name,
            "resource_type": resource.resource_type.value,
            "capacity": resource.capacity,
            "location": resource.location,
            "description": resource.description,
            "is_active": resource.is_active
        }
    
    def _dict_to_resource(self, data: Dict[str, Any]) -> Resource:
        """Converte un dizionario in Resource."""
        data["resource_type"] = ResourceType(data["resource_type"])
        return Resource(**data)
    
    def _reservation_to_dict(self, reservation: Reservation) -> Dict[str, Any]:
        """Converte una Reservation in dizionario."""
        return {
            "id": reservation.id,
            "user_id": reservation.user_id,
            "resource_id": reservation.resource_id,
            "start_time": reservation.start_time.isoformat(),
            "end_time": reservation.end_time.isoformat(),
            "status": reservation.status.value,
            "purpose": reservation.purpose,
            "notes": reservation.notes,
            "created_at": reservation.created_at.isoformat(),
            "updated_at": reservation.updated_at.isoformat()
        }
    
    def _dict_to_reservation(self, data: Dict[str, Any]) -> Reservation:
        """Converte un dizionario in Reservation."""
        data["start_time"] = datetime.fromisoformat(data["start_time"])
        data["end_time"] = datetime.fromisoformat(data["end_time"])
        data["created_at"] = datetime.fromisoformat(data["created_at"])
        data["updated_at"] = datetime.fromisoformat(data["updated_at"])
        data["status"] = ReservationStatus(data["status"])
        return Reservation(**data)
    
    # === Operazioni di Salvataggio/Caricamento ===
    
    def save_all(self, users: List[User], resources: List[Resource], 
                 reservations: List[Reservation]):
        """Salva tutti i dati."""
        data = {
            "users": [self._user_to_dict(u) for u in users],
            "resources": [self._resource_to_dict(r) for r in resources],
            "reservations": [self._reservation_to_dict(r) for r in reservations]
        }
        self._save_data(data)
    
    def load_all(self) -> tuple[List[User], List[Resource], List[Reservation]]:
        """Carica tutti i dati."""
        data = self._load_data()
        
        users = [self._dict_to_user(u) for u in data.get("users", [])]
        resources = [self._dict_to_resource(r) for r in data.get("resources", [])]
        reservations = [self._dict_to_reservation(r) for r in data.get("reservations", [])]
        
        return users, resources, reservations
    
    def backup(self, backup_file: str):
        """Crea un backup dei dati."""
        data = self._load_data()
        with open(backup_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
