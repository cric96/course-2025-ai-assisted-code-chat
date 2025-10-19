"""
Test unitari per il sistema di gestione prenotazioni.

Esegui con: pytest test/ -v
"""

import pytest
from datetime import datetime, timedelta
import sys
from pathlib import Path

# Aggiungi src al path per gli import
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from models import User, Resource, Reservation, ResourceType, ReservationStatus
from reservation_manager import ReservationManager


@pytest.fixture
def manager():
    """Fixture che crea un manager pulito per ogni test."""
    return ReservationManager()


@pytest.fixture
def sample_user():
    """Fixture per un utente di esempio."""
    return User("user1", "Test User", "test@example.com")


@pytest.fixture
def sample_resource():
    """Fixture per una risorsa di esempio."""
    return Resource("res1", "Sala Test", ResourceType.MEETING_ROOM, capacity=5)


@pytest.fixture
def sample_reservation(sample_user, sample_resource):
    """Fixture per una prenotazione di esempio."""
    tomorrow = datetime.now() + timedelta(days=1)
    return Reservation(
        "rsv1",
        sample_user.id,
        sample_resource.id,
        tomorrow.replace(hour=9, minute=0),
        tomorrow.replace(hour=11, minute=0)
    )


class TestUser:
    """Test per la classe User."""
    
    def test_user_creation(self):
        """Test creazione utente valido."""
        user = User("u1", "Mario Rossi", "mario@example.com")
        assert user.name == "Mario Rossi"
        assert user.email == "mario@example.com"
    
    def test_invalid_email(self):
        """Test che email invalida sollevi eccezione."""
        with pytest.raises(ValueError):
            User("u1", "Test", "invalid-email")


class TestResource:
    """Test per la classe Resource."""
    
    def test_resource_creation(self):
        """Test creazione risorsa valida."""
        resource = Resource("r1", "Sala A", ResourceType.MEETING_ROOM, capacity=10)
        assert resource.name == "Sala A"
        assert resource.capacity == 10
    
    def test_invalid_capacity(self):
        """Test che capacità < 1 sollevi eccezione."""
        with pytest.raises(ValueError):
            Resource("r1", "Test", ResourceType.MEETING_ROOM, capacity=0)


class TestReservation:
    """Test per la classe Reservation."""
    
    def test_reservation_creation(self, sample_reservation):
        """Test creazione prenotazione valida."""
        assert sample_reservation.status == ReservationStatus.PENDING
        assert sample_reservation.duration() == timedelta(hours=2)
    
    def test_invalid_times(self, sample_user, sample_resource):
        """Test che date invalide sollevino eccezioni."""
        tomorrow = datetime.now() + timedelta(days=1)
        
        # Fine prima dell'inizio
        with pytest.raises(ValueError):
            Reservation(
                "rsv1", sample_user.id, sample_resource.id,
                tomorrow.replace(hour=11),
                tomorrow.replace(hour=9)
            )
    
    def test_past_reservation(self, sample_user, sample_resource):
        """Test che prenotazioni nel passato sollevino eccezione."""
        yesterday = datetime.now() - timedelta(days=1)
        with pytest.raises(ValueError):
            Reservation(
                "rsv1", sample_user.id, sample_resource.id,
                yesterday.replace(hour=9),
                yesterday.replace(hour=11)
            )
    
    def test_overlaps_with(self, sample_user, sample_resource):
        """Test rilevamento sovrapposizioni."""
        tomorrow = datetime.now() + timedelta(days=1)
        
        rsv1 = Reservation(
            "r1", sample_user.id, sample_resource.id,
            tomorrow.replace(hour=9),
            tomorrow.replace(hour=11)
        )
        
        rsv2 = Reservation(
            "r2", sample_user.id, sample_resource.id,
            tomorrow.replace(hour=10),
            tomorrow.replace(hour=12)
        )
        
        assert rsv1.overlaps_with(rsv2)
        assert rsv2.overlaps_with(rsv1)


class TestReservationManager:
    """Test per la classe ReservationManager."""
    
    def test_add_user(self, manager, sample_user):
        """Test aggiunta utente."""
        manager.add_user(sample_user)
        assert len(manager.users) == 1
        assert manager.get_user(sample_user.id) == sample_user
    
    def test_duplicate_user_email(self, manager, sample_user):
        """Test che email duplicata sollevi eccezione."""
        manager.add_user(sample_user)
        duplicate = User("u2", "Other", sample_user.email)
        with pytest.raises(ValueError):
            manager.add_user(duplicate)
    
    def test_add_resource(self, manager, sample_resource):
        """Test aggiunta risorsa."""
        manager.add_resource(sample_resource)
        assert len(manager.resources) == 1
        assert manager.get_resource(sample_resource.id) == sample_resource
    
    def test_create_reservation(self, manager, sample_user, sample_resource, sample_reservation):
        """Test creazione prenotazione valida."""
        manager.add_user(sample_user)
        manager.add_resource(sample_resource)
        
        created = manager.create_reservation(sample_reservation)
        assert created.status == ReservationStatus.CONFIRMED
        assert len(manager.reservations) == 1
    
    def test_create_reservation_nonexistent_user(self, manager, sample_resource, sample_reservation):
        """Test che prenotazione con utente inesistente fallisca."""
        manager.add_resource(sample_resource)
        
        with pytest.raises(ValueError):
            manager.create_reservation(sample_reservation)
    
    def test_conflict_detection(self, manager, sample_user, sample_resource):
        """Test rilevamento conflitti."""
        manager.add_user(sample_user)
        manager.add_resource(sample_resource)
        
        tomorrow = datetime.now() + timedelta(days=1)
        
        rsv1 = Reservation(
            "r1", sample_user.id, sample_resource.id,
            tomorrow.replace(hour=9),
            tomorrow.replace(hour=11)
        )
        manager.create_reservation(rsv1)
        
        # Prenotazione sovrapposta
        rsv2 = Reservation(
            "r2", sample_user.id, sample_resource.id,
            tomorrow.replace(hour=10),
            tomorrow.replace(hour=12)
        )
        
        with pytest.raises(ValueError, match="Conflitto"):
            manager.create_reservation(rsv2)
    
    def test_cancel_reservation(self, manager, sample_user, sample_resource, sample_reservation):
        """Test cancellazione prenotazione."""
        manager.add_user(sample_user)
        manager.add_resource(sample_resource)
        created = manager.create_reservation(sample_reservation)
        
        cancelled = manager.cancel_reservation(created.id)
        assert cancelled.status == ReservationStatus.CANCELLED
    
    def test_get_available_slots(self, manager, sample_user, sample_resource):
        """Test ricerca slot disponibili."""
        manager.add_user(sample_user)
        manager.add_resource(sample_resource)
        
        tomorrow = datetime.now() + timedelta(days=1)
        
        # Prenota 10-12
        rsv = Reservation(
            "r1", sample_user.id, sample_resource.id,
            tomorrow.replace(hour=10, minute=0),
            tomorrow.replace(hour=12, minute=0)
        )
        manager.create_reservation(rsv)
        
        # Cerca slot da 1 ora
        slots = manager.get_available_slots(
            sample_resource.id, 
            tomorrow, 
            timedelta(hours=1)
        )
        
        # Dovrebbero esserci slot prima delle 10 e dopo le 12
        assert len(slots) > 0
        
        # Verifica che nessuno slot sia tra 10 e 12
        for start, end in slots:
            assert not (start.hour >= 10 and end.hour <= 12)
    
    def test_statistics(self, manager, sample_user, sample_resource):
        """Test calcolo statistiche."""
        manager.add_user(sample_user)
        manager.add_resource(sample_resource)
        
        stats = manager.get_statistics()
        assert stats['total_users'] == 1
        assert stats['total_resources'] == 1
        assert stats['total_reservations'] == 0
