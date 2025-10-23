"""
Database utilities for Supabase integration
"""
import logging
from django.conf import settings
from django.core.management import call_command
from django.db import connection
from supabase import create_client, Client

logger = logging.getLogger(__name__)


class SupabaseDatabaseManager:
    """
    Utility class for managing Supabase database operations
    """
    
    def __init__(self):
        if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_ROLE_KEY:
            raise ValueError("Supabase URL and Service Role Key must be configured")
        
        self.supabase: Client = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_SERVICE_ROLE_KEY
        )
    
    def test_connection(self):
        """
        Test the database connection
        """
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
                return result[0] == 1
        except Exception as e:
            logger.error(f"Database connection test failed: {str(e)}")
            return False
    
    def get_database_info(self):
        """
        Get database information
        """
        try:
            with connection.cursor() as cursor:
                # Get database version
                cursor.execute("SELECT version()")
                version = cursor.fetchone()[0]
                
                # Get current database name
                cursor.execute("SELECT current_database()")
                db_name = cursor.fetchone()[0]
                
                # Get current user
                cursor.execute("SELECT current_user")
                current_user = cursor.fetchone()[0]
                
                return {
                    'version': version,
                    'database_name': db_name,
                    'current_user': current_user,
                    'connection_status': 'connected'
                }
        except Exception as e:
            logger.error(f"Failed to get database info: {str(e)}")
            return {
                'connection_status': 'error',
                'error': str(e)
            }
    
    def list_tables(self):
        """
        List all tables in the database
        """
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT table_name 
                    FROM information_schema.tables 
                    WHERE table_schema = 'public'
                    ORDER BY table_name
                """)
                tables = [row[0] for row in cursor.fetchall()]
                return tables
        except Exception as e:
            logger.error(f"Failed to list tables: {str(e)}")
            return []
    
    def get_table_info(self, table_name):
        """
        Get information about a specific table
        """
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT column_name, data_type, is_nullable, column_default
                    FROM information_schema.columns
                    WHERE table_name = %s AND table_schema = 'public'
                    ORDER BY ordinal_position
                """, [table_name])
                
                columns = []
                for row in cursor.fetchall():
                    columns.append({
                        'name': row[0],
                        'type': row[1],
                        'nullable': row[2] == 'YES',
                        'default': row[3]
                    })
                
                return columns
        except Exception as e:
            logger.error(f"Failed to get table info for {table_name}: {str(e)}")
            return []
    
    def run_migrations(self):
        """
        Run Django migrations on the Supabase database
        """
        try:
            logger.info("Running Django migrations on Supabase database...")
            call_command('migrate', verbosity=2)
            logger.info("Migrations completed successfully")
            return True
        except Exception as e:
            logger.error(f"Migration failed: {str(e)}")
            return False
    
    def create_superuser(self, username, email, password):
        """
        Create a Django superuser
        """
        try:
            from django.contrib.auth.models import User
            
            if User.objects.filter(username=username).exists():
                logger.warning(f"User {username} already exists")
                return False
            
            user = User.objects.create_superuser(username, email, password)
            logger.info(f"Superuser {username} created successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to create superuser: {str(e)}")
            return False
    
    def setup_row_level_security(self):
        """
        Set up Row Level Security (RLS) policies for Supabase
        """
        try:
            with connection.cursor() as cursor:
                # Enable RLS on auth.users table (if it exists)
                cursor.execute("""
                    DO $$
                    BEGIN
                        IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'auth.users') THEN
                            ALTER TABLE auth.users ENABLE ROW LEVEL SECURITY;
                        END IF;
                    END $$;
                """)
                
                # Create policies for Django tables
                policies = [
                    # Policy for Generation table
                    """
                    CREATE POLICY IF NOT EXISTS "Users can view their own generations" 
                    ON generations 
                    FOR SELECT 
                    USING (user_id = auth.uid()::text);
                    """,
                    
                    # Policy for CustomUser table
                    """
                    CREATE POLICY IF NOT EXISTS "Users can view their own profile" 
                    ON users 
                    FOR SELECT 
                    USING (id = auth.uid()::text);
                    """,
                ]
                
                for policy in policies:
                    try:
                        cursor.execute(policy)
                    except Exception as e:
                        logger.warning(f"Policy creation failed (may already exist): {str(e)}")
                
                logger.info("Row Level Security policies set up successfully")
                return True
        except Exception as e:
            logger.error(f"Failed to setup RLS: {str(e)}")
            return False
    
    def backup_database(self, backup_name=None):
        """
        Create a database backup (this would typically be done via Supabase dashboard)
        """
        logger.info("Database backup functionality should be performed via Supabase dashboard")
        logger.info("Visit your Supabase project dashboard > Settings > Database > Backups")
        return True
    
    def get_connection_string(self):
        """
        Get the database connection string for external tools
        """
        if not settings.SUPABASE_DB_HOST:
            return None
        
        return f"REDACTED_SECRET"
