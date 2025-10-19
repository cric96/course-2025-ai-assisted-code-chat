"""
Interfaccia a linea di comando per il sistema di gestione prenotazioni.

Fornisce comandi per interagire con il sistema.
"""

import argparse
from datetime import datetime, timedelta
from .models import User, Resource, Reservation, ResourceType, ReservationStatus
from .reservation_manager import ReservationManager
from .storage import JsonStorage


def setup_demo_data(manager: ReservationManager):
    """Crea dati di esempio per testare il sistema."""
    # Aggiungi utenti
    users = [
        User("", "Mario Rossi", "mario.rossi@example.com", "+39 333 1234567", "IT"),
        User("", "Laura Bianchi", "laura.bianchi@example.com", "+39 333 7654321", "HR"),
        User("", "Giovanni Verdi", "giovanni.verdi@example.com", "+39 333 9876543", "Sales")
    ]
    for user in users:
        manager.add_user(user)
    
    # Aggiungi risorse
    resources = [
        Resource("", "Sala Riunioni A", ResourceType.MEETING_ROOM, 10, "Piano 1", 
                "Sala con proiettore e lavagna"),
        Resource("", "Sala Riunioni B", ResourceType.MEETING_ROOM, 6, "Piano 2",
                "Sala piccola per meeting rapidi"),
        Resource("", "Proiettore HD", ResourceType.EQUIPMENT, 1, "Magazzino"),
        Resource("", "Auto Aziendale 1", ResourceType.VEHICLE, 4, "Parcheggio"),
        Resource("", "Postazione Hot Desk 5", ResourceType.WORKSPACE, 1, "Open Space")
    ]
    for resource in resources:
        manager.add_resource(resource)
    
    # Aggiungi alcune prenotazioni di esempio
    tomorrow = datetime.now() + timedelta(days=1)
    reservations = [
        Reservation(
            "", users[0].id, resources[0].id,
            tomorrow.replace(hour=9, minute=0),
            tomorrow.replace(hour=11, minute=0),
            purpose="Riunione di team"
        ),
        Reservation(
            "", users[1].id, resources[1].id,
            tomorrow.replace(hour=14, minute=0),
            tomorrow.replace(hour=15, minute=30),
            purpose="Colloquio"
        )
    ]
    for reservation in reservations:
        manager.create_reservation(reservation)


def cmd_list_resources(manager: ReservationManager, args):
    """Comando per listare le risorse."""
    resource_type = None
    if args.type:
        try:
            resource_type = ResourceType(args.type)
        except ValueError:
            print(f"Tipo risorsa non valido: {args.type}")
            print(f"Tipi disponibili: {[t.value for t in ResourceType]}")
            return
    
    resources = manager.list_resources(resource_type)
    
    if not resources:
        print("Nessuna risorsa trovata.")
        return
    
    print(f"\n{'ID':<10} {'Nome':<25} {'Tipo':<20} {'Capacità':<10} {'Ubicazione'}")
    print("-" * 85)
    for r in resources:
        print(f"{r.id[:8]:<10} {r.name:<25} {r.resource_type.value:<20} "
              f"{r.capacity:<10} {r.location or 'N/A'}")


def cmd_list_reservations(manager: ReservationManager, args):
    """Comando per listare le prenotazioni."""
    reservations = manager.list_reservations(
        user_id=args.user_id,
        resource_id=args.resource_id
    )
    
    if not reservations:
        print("Nessuna prenotazione trovata.")
        return
    
    print(f"\n{'ID':<10} {'Utente':<15} {'Risorsa':<20} {'Inizio':<17} {'Fine':<17} {'Status'}")
    print("-" * 95)
    for r in reservations:
        user = manager.get_user(r.user_id)
        resource = manager.get_resource(r.resource_id)
        print(f"{r.id[:8]:<10} {user.name[:15]:<15} {resource.name[:20]:<20} "
              f"{r.start_time.strftime('%Y-%m-%d %H:%M'):<17} "
              f"{r.end_time.strftime('%Y-%m-%d %H:%M'):<17} "
              f"{r.status.value}")


def cmd_create_reservation(manager: ReservationManager, args):
    """Comando per creare una prenotazione."""
    try:
        start_time = datetime.fromisoformat(args.start_time)
        end_time = datetime.fromisoformat(args.end_time)
        
        reservation = Reservation(
            "", args.user_id, args.resource_id,
            start_time, end_time,
            purpose=args.purpose
        )
        
        created = manager.create_reservation(reservation)
        print(f"✓ Prenotazione creata con successo!")
        print(f"  ID: {created.id}")
        print(f"  Periodo: {created.start_time} - {created.end_time}")
        
    except ValueError as e:
        print(f"✗ Errore: {e}")
    except Exception as e:
        print(f"✗ Errore imprevisto: {e}")


def cmd_cancel_reservation(manager: ReservationManager, args):
    """Comando per cancellare una prenotazione."""
    try:
        cancelled = manager.cancel_reservation(args.reservation_id)
        print(f"✓ Prenotazione {cancelled.id} cancellata con successo!")
    except ValueError as e:
        print(f"✗ Errore: {e}")


def cmd_check_availability(manager: ReservationManager, args):
    """Comando per verificare disponibilità."""
    try:
        date = datetime.fromisoformat(args.date)
        duration = timedelta(hours=args.duration)
        
        slots = manager.get_available_slots(args.resource_id, date, duration)
        
        if not slots:
            print(f"Nessuno slot disponibile per la data {date.date()}")
            return
        
        resource = manager.get_resource(args.resource_id)
        print(f"\nSlot disponibili per {resource.name} il {date.date()}:")
        print(f"(durata slot: {args.duration}h)")
        print("-" * 50)
        for start, end in slots:
            print(f"  {start.strftime('%H:%M')} - {end.strftime('%H:%M')}")
        
    except ValueError as e:
        print(f"✗ Errore: {e}")


def cmd_stats(manager: ReservationManager, args):
    """Comando per visualizzare statistiche."""
    stats = manager.get_statistics()
    
    print("\n=== Statistiche Sistema ===")
    print(f"Prenotazioni totali: {stats['total_reservations']}")
    print(f"  - Attive: {stats['active_reservations']}")
    print(f"  - Cancellate: {stats['cancelled_reservations']}")
    print(f"  - Completate: {stats['completed_reservations']}")
    print(f"\nUtenti registrati: {stats['total_users']}")
    print(f"Risorse totali: {stats['total_resources']}")
    print(f"  - Attive: {stats['active_resources']}")


def main():
    """Funzione principale."""
    parser = argparse.ArgumentParser(
        description="Sistema di Gestione Prenotazioni",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Comandi disponibili')
    
    # Comando: list-resources
    parser_list_res = subparsers.add_parser('list-resources', help='Lista risorse')
    parser_list_res.add_argument('--type', help='Filtra per tipo risorsa')
    
    # Comando: list-reservations
    parser_list_rsv = subparsers.add_parser('list-reservations', help='Lista prenotazioni')
    parser_list_rsv.add_argument('--user-id', help='Filtra per utente')
    parser_list_rsv.add_argument('--resource-id', help='Filtra per risorsa')
    
    # Comando: create-reservation
    parser_create = subparsers.add_parser('create-reservation', help='Crea prenotazione')
    parser_create.add_argument('user_id', help='ID utente')
    parser_create.add_argument('resource_id', help='ID risorsa')
    parser_create.add_argument('start_time', help='Inizio (YYYY-MM-DD HH:MM:SS)')
    parser_create.add_argument('end_time', help='Fine (YYYY-MM-DD HH:MM:SS)')
    parser_create.add_argument('--purpose', help='Scopo della prenotazione')
    
    # Comando: cancel-reservation
    parser_cancel = subparsers.add_parser('cancel-reservation', help='Cancella prenotazione')
    parser_cancel.add_argument('reservation_id', help='ID prenotazione')
    
    # Comando: check-availability
    parser_avail = subparsers.add_parser('check-availability', help='Verifica disponibilità')
    parser_avail.add_argument('resource_id', help='ID risorsa')
    parser_avail.add_argument('date', help='Data (YYYY-MM-DD)')
    parser_avail.add_argument('--duration', type=float, default=1.0, 
                             help='Durata slot in ore (default: 1)')
    
    # Comando: stats
    subparsers.add_parser('stats', help='Mostra statistiche')
    
    # Comando: init-demo
    subparsers.add_parser('init-demo', help='Inizializza dati di esempio')
    
    args = parser.parse_args()
    
    # Inizializza manager e storage
    storage = JsonStorage()
    manager = ReservationManager()
    
    # Carica dati esistenti
    try:
        users, resources, reservations = storage.load_all()
        manager.users = users
        manager.resources = resources
        manager.reservations = reservations
    except:
        pass  # Se non ci sono dati, parte vuoto
    
    # Esegui comando
    if args.command == 'list-resources':
        cmd_list_resources(manager, args)
    elif args.command == 'list-reservations':
        cmd_list_reservations(manager, args)
    elif args.command == 'create-reservation':
        cmd_create_reservation(manager, args)
    elif args.command == 'cancel-reservation':
        cmd_cancel_reservation(manager, args)
    elif args.command == 'check-availability':
        cmd_check_availability(manager, args)
    elif args.command == 'stats':
        cmd_stats(manager, args)
    elif args.command == 'init-demo':
        setup_demo_data(manager)
        print("✓ Dati di esempio inizializzati!")
    else:
        parser.print_help()
    
    # Salva eventuali modifiche
    storage.save_all(manager.users, manager.resources, manager.reservations)


if __name__ == "__main__":
    main()
