"""
Logica principale per la gestione delle prenotazioni.

Questo modulo gestisce tutte le operazioni CRUD sulle prenotazioni
e implementa la logica di business.
"""

from datetime import datetime, timedelta
from typing import List, Optional, Dict
from .models import Reservation, Resource, User, ReservationStatus, ResourceType


class ReservationManager:
    """Gestisce le operazioni sulle prenotazioni."""
    
    def __init__(self):
        self.reservations: List[Reservation] = []
        self.resources: List[Resource] = []
        self.users: List[User] = []
    
    # === Gestione Utenti ===
    
    def add_user(self, user: User) -> User:
        """Aggiunge un nuovo utente al sistema."""
        if any(u.email == user.email for u in self.users):
            raise ValueError(f"Utente con email {user.email} già esistente")
        self.users.append(user)
        return user
    
    def get_user(self, user_id: str) -> Optional[User]:
        """Recupera un utente per ID."""
        return next((u for u in self.users if u.id == user_id), None)
    
    # === Gestione Risorse ===
    
    def add_resource(self, resource: Resource) -> Resource:
        """Aggiunge una nuova risorsa al sistema."""
        if any(r.name == resource.name for r in self.resources):
            raise ValueError(f"Risorsa con nome {resource.name} già esistente")
        self.resources.append(resource)
        return resource
    
    def get_resource(self, resource_id: str) -> Optional[Resource]:
        """Recupera una risorsa per ID."""
        return next((r for r in self.resources if r.id == resource_id), None)
    
    def list_resources(self, resource_type: Optional[ResourceType] = None) -> List[Resource]:
        """Lista tutte le risorse, opzionalmente filtrate per tipo."""
        if resource_type:
            return [r for r in self.resources if r.resource_type == resource_type and r.is_active]
        return [r for r in self.resources if r.is_active]
    
    # === Gestione Prenotazioni ===
    
    def create_reservation(self, reservation: Reservation) -> Reservation:
        """
        Crea una nuova prenotazione.
        
        Verifica che:
        - L'utente esista
        - La risorsa esista e sia attiva
        - Non ci siano conflitti con altre prenotazioni
        """
        # Verifica esistenza utente
        user = self.get_user(reservation.user_id)
        if not user:
            raise ValueError(f"Utente {reservation.user_id} non trovato")
        
        # Verifica esistenza risorsa
        resource = self.get_resource(reservation.resource_id)
        if not resource:
            raise ValueError(f"Risorsa {reservation.resource_id} non trovata")
        
        if not resource.is_active:
            raise ValueError(f"Risorsa {resource.name} non è attiva")
        
        # Verifica conflitti
        conflicts = self.check_conflicts(reservation)
        if conflicts:
            conflict_details = ", ".join([c.id[:8] for c in conflicts])
            raise ValueError(f"Conflitto con prenotazioni esistenti: {conflict_details}")
        
        reservation.status = ReservationStatus.CONFIRMED
        self.reservations.append(reservation)
        return reservation
    
    def check_conflicts(self, reservation: Reservation) -> List[Reservation]:
        """Verifica se ci sono conflitti con prenotazioni esistenti."""
        conflicts = []
        for existing in self.reservations:
            if not existing.is_active():
                continue
            if reservation.overlaps_with(existing):
                conflicts.append(existing)
        return conflicts
    
    def cancel_reservation(self, reservation_id: str) -> Reservation:
        """Cancella una prenotazione."""
        reservation = self.get_reservation(reservation_id)
        if not reservation:
            raise ValueError(f"Prenotazione {reservation_id} non trovata")
        
        if reservation.status == ReservationStatus.CANCELLED:
            raise ValueError("Prenotazione già cancellata")
        
        if reservation.status == ReservationStatus.COMPLETED:
            raise ValueError("Non puoi cancellare una prenotazione già completata")
        
        reservation.status = ReservationStatus.CANCELLED
        reservation.updated_at = datetime.now()
        return reservation
    
    def get_reservation(self, reservation_id: str) -> Optional[Reservation]:
        """Recupera una prenotazione per ID."""
        return next((r for r in self.reservations if r.id == reservation_id), None)
    
    def list_reservations(
        self, 
        user_id: Optional[str] = None,
        resource_id: Optional[str] = None,
        status: Optional[ReservationStatus] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[Reservation]:
        """
        Lista le prenotazioni con vari filtri opzionali.
        """
        results = self.reservations.copy()
        
        if user_id:
            results = [r for r in results if r.user_id == user_id]
        
        if resource_id:
            results = [r for r in results if r.resource_id == resource_id]
        
        if status:
            results = [r for r in results if r.status == status]
        
        if start_date:
            results = [r for r in results if r.start_time >= start_date]
        
        if end_date:
            results = [r for r in results if r.end_time <= end_date]
        
        return sorted(results, key=lambda x: x.start_time)
    
    def get_available_slots(
        self, 
        resource_id: str, 
        date: datetime,
        slot_duration: timedelta = timedelta(hours=1)
    ) -> List[tuple[datetime, datetime]]:
        """
        Trova gli slot disponibili per una risorsa in un dato giorno.
        
        Assume orario lavorativo 8:00-18:00.
        """
        resource = self.get_resource(resource_id)
        if not resource:
            raise ValueError(f"Risorsa {resource_id} non trovata")
        
        # Definisci orario lavorativo
        start_of_day = date.replace(hour=8, minute=0, second=0, microsecond=0)
        end_of_day = date.replace(hour=18, minute=0, second=0, microsecond=0)
        
        # Ottieni prenotazioni esistenti per quella risorsa in quel giorno
        day_reservations = [
            r for r in self.reservations
            if r.resource_id == resource_id 
            and r.is_active()
            and r.start_time.date() == date.date()
        ]
        
        available_slots = []
        current_time = start_of_day
        
        while current_time + slot_duration <= end_of_day:
            slot_end = current_time + slot_duration
            
            # Verifica se lo slot è libero
            is_free = True
            for reservation in day_reservations:
                if (current_time < reservation.end_time and 
                    slot_end > reservation.start_time):
                    is_free = False
                    break
            
            if is_free:
                available_slots.append((current_time, slot_end))
            
            current_time += slot_duration
        
        return available_slots
    
    def get_statistics(self) -> Dict:
        """Calcola statistiche generali sulle prenotazioni."""
        total = len(self.reservations)
        active = len([r for r in self.reservations if r.is_active()])
        cancelled = len([r for r in self.reservations if r.status == ReservationStatus.CANCELLED])
        completed = len([r for r in self.reservations if r.status == ReservationStatus.COMPLETED])
        
        return {
            "total_reservations": total,
            "active_reservations": active,
            "cancelled_reservations": cancelled,
            "completed_reservations": completed,
            "total_users": len(self.users),
            "total_resources": len(self.resources),
            "active_resources": len([r for r in self.resources if r.is_active])
        }
