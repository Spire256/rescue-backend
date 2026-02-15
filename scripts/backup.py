# ============================================================================
# FILE: scripts/backup.py
# ============================================================================
"""Database backup utility script."""
import os
import subprocess
from datetime import datetime
from decouple import config


def create_database_backup():
    """Create PostgreSQL database backup."""
    
    # Get database credentials from environment
    db_name = config('DB_NAME', default='rescue_db')
    db_user = config('DB_USER', default='postgres')
    db_password = config('DB_PASSWORD', default='')
    db_host = config('DB_HOST', default='localhost')
    db_port = config('DB_PORT', default='5432')
    
    # Create backup directory if it doesn't exist
    backup_dir = os.path.join(os.path.dirname(__file__), '..', 'backups')
    os.makedirs(backup_dir, exist_ok=True)
    
    # Generate backup filename with timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = os.path.join(backup_dir, f'rescue_db_backup_{timestamp}.sql')
    
    # Set PostgreSQL password environment variable
    env = os.environ.copy()
    env['PGPASSWORD'] = db_password
    
    # Construct pg_dump command
    command = [
        'pg_dump',
        '-h', db_host,
        '-p', db_port,
        '-U', db_user,
        '-F', 'c',  # Custom format
        '-b',       # Include blobs
        '-v',       # Verbose
        '-f', backup_file,
        db_name
    ]
    
    try:
        print(f"Starting database backup to {backup_file}...")
        
        # Execute backup
        subprocess.run(
            command,
            env=env,
            check=True,
            capture_output=True,
            text=True
        )
        
        print(f"✓ Backup completed successfully: {backup_file}")
        print(f"  File size: {os.path.getsize(backup_file) / (1024 * 1024):.2f} MB")
        
        return backup_file
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Backup failed: {e.stderr}")
        return None
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return None


def restore_database_backup(backup_file):
    """Restore PostgreSQL database from backup."""
    
    if not os.path.exists(backup_file):
        print(f"✗ Backup file not found: {backup_file}")
        return False
    
    # Get database credentials
    db_name = config('DB_NAME', default='rescue_db')
    db_user = config('DB_USER', default='postgres')
    db_password = config('DB_PASSWORD', default='')
    db_host = config('DB_HOST', default='localhost')
    db_port = config('DB_PORT', default='5432')
    
    # Set PostgreSQL password
    env = os.environ.copy()
    env['PGPASSWORD'] = db_password
    
    # Construct pg_restore command
    command = [
        'pg_restore',
        '-h', db_host,
        '-p', db_port,
        '-U', db_user,
        '-d', db_name,
        '-v',
        '--clean',  # Clean (drop) database objects before recreating
        backup_file
    ]
    
    try:
        print(f"Starting database restore from {backup_file}...")
        
        # Execute restore
        subprocess.run(
            command,
            env=env,
            check=True,
            capture_output=True,
            text=True
        )
        
        print(f"✓ Database restored successfully from {backup_file}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Restore failed: {e.stderr}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return False


def cleanup_old_backups(days_to_keep=30):
    """Delete backup files older than specified days."""
    
    backup_dir = os.path.join(os.path.dirname(__file__), '..', 'backups')
    
    if not os.path.exists(backup_dir):
        print("No backups directory found")
        return
    
    from datetime import timedelta
    
    cutoff_date = datetime.now() - timedelta(days=days_to_keep)
    deleted_count = 0
    
    print(f"Cleaning up backups older than {days_to_keep} days...")
    
    for filename in os.listdir(backup_dir):
        if filename.startswith('rescue_db_backup_') and filename.endswith('.sql'):
            file_path = os.path.join(backup_dir, filename)
            file_modified = datetime.fromtimestamp(os.path.getmtime(file_path))
            
            if file_modified < cutoff_date:
                try:
                    os.remove(file_path)
                    print(f"✓ Deleted old backup: {filename}")
                    deleted_count += 1
                except Exception as e:
                    print(f"✗ Failed to delete {filename}: {str(e)}")
    
    print(f"Cleanup completed. Deleted {deleted_count} old backup(s)")


def list_backups():
    """List all available backup files."""
    
    backup_dir = os.path.join(os.path.dirname(__file__), '..', 'backups')
    
    if not os.path.exists(backup_dir):
        print("No backups directory found")
        return []
    
    backups = []
    
    for filename in os.listdir(backup_dir):
        if filename.startswith('rescue_db_backup_') and filename.endswith('.sql'):
            file_path = os.path.join(backup_dir, filename)
            file_size = os.path.getsize(file_path) / (1024 * 1024)  # MB
            file_modified = datetime.fromtimestamp(os.path.getmtime(file_path))
            
            backups.append({
                'filename': filename,
                'path': file_path,
                'size_mb': file_size,
                'created': file_modified
            })
    
    # Sort by creation date (newest first)
    backups.sort(key=lambda x: x['created'], reverse=True)
    
    if backups:
        print("\nAvailable backups:")
        print("-" * 80)
        for backup in backups:
            print(f"{backup['filename']}")
            print(f"  Size: {backup['size_mb']:.2f} MB")
            print(f"  Created: {backup['created'].strftime('%Y-%m-%d %H:%M:%S')}")
            print()
    else:
        print("No backups found")
    
    return backups


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python backup.py create           - Create new backup")
        print("  python backup.py restore <file>   - Restore from backup")
        print("  python backup.py list             - List all backups")
        print("  python backup.py cleanup [days]   - Delete old backups (default: 30 days)")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == 'create':
        create_database_backup()
    elif command == 'restore' and len(sys.argv) > 2:
        restore_database_backup(sys.argv[2])
    elif command == 'list':
        list_backups()
    elif command == 'cleanup':
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 30
        cleanup_old_backups(days)
    else:
        print("Invalid command")
        sys.exit(1)