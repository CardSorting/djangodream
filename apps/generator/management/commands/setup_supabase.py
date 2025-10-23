"""
Django management command to set up Supabase database
"""
from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from apps.generator.database_utils import SupabaseDatabaseManager


class Command(BaseCommand):
    help = 'Set up Supabase database for the AI Dream Bees application'

    def add_arguments(self, parser):
        parser.add_argument(
            '--test-connection',
            action='store_true',
            help='Test the database connection',
        )
        parser.add_argument(
            '--run-migrations',
            action='store_true',
            help='Run Django migrations',
        )
        parser.add_argument(
            '--setup-rls',
            action='store_true',
            help='Set up Row Level Security policies',
        )
        parser.add_argument(
            '--create-superuser',
            action='store_true',
            help='Create a Django superuser',
        )
        parser.add_argument(
            '--all',
            action='store_true',
            help='Run all setup tasks',
        )

    def handle(self, *args, **options):
        # Check if Supabase is configured
        if not settings.SUPABASE_DB_HOST or not settings.SUPABASE_DB_PASSWORD:
            raise CommandError(
                'Supabase database not configured. Please set the following environment variables:\n'
                'SUPABASE_DB_HOST, SUPABASE_DB_PASSWORD, SUPABASE_DB_USER, SUPABASE_DB_NAME'
            )

        try:
            db_manager = SupabaseDatabaseManager()
        except Exception as e:
            raise CommandError(f'Failed to initialize database manager: {str(e)}')

        # Test connection
        if options['test_connection'] or options['all']:
            self.stdout.write('Testing database connection...')
            if db_manager.test_connection():
                self.stdout.write(
                    self.style.SUCCESS('✓ Database connection successful')
                )
                
                # Show database info
                info = db_manager.get_database_info()
                self.stdout.write(f'Database: {info.get("database_name", "Unknown")}')
                self.stdout.write(f'User: {info.get("current_user", "Unknown")}')
                self.stdout.write(f'Version: {info.get("version", "Unknown")[:50]}...')
            else:
                raise CommandError('✗ Database connection failed')

        # Run migrations
        if options['run_migrations'] or options['all']:
            self.stdout.write('Running Django migrations...')
            if db_manager.run_migrations():
                self.stdout.write(
                    self.style.SUCCESS('✓ Migrations completed successfully')
                )
            else:
                raise CommandError('✗ Migrations failed')

        # Set up Row Level Security
        if options['setup_rls'] or options['all']:
            self.stdout.write('Setting up Row Level Security policies...')
            if db_manager.setup_row_level_security():
                self.stdout.write(
                    self.style.SUCCESS('✓ RLS policies set up successfully')
                )
            else:
                self.stdout.write(
                    self.style.WARNING('⚠ RLS setup had issues (check logs)')
                )

        # Create superuser
        if options['create_superuser'] or options['all']:
            self.stdout.write('Creating Django superuser...')
            username = input('Enter username: ')
            email = input('Enter email: ')
            password = input('Enter password: ')
            
            if db_manager.create_superuser(username, email, password):
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Superuser {username} created successfully')
                )
            else:
                raise CommandError('✗ Failed to create superuser')

        # Show tables
        if options['all']:
            self.stdout.write('\nDatabase tables:')
            tables = db_manager.list_tables()
            for table in tables:
                self.stdout.write(f'  - {table}')

        if not any([options['test_connection'], options['run_migrations'], 
                   options['setup_rls'], options['create_superuser'], options['all']]):
            self.stdout.write(
                self.style.WARNING(
                    'No actions specified. Use --help to see available options.\n'
                    'Use --all to run all setup tasks.'
                )
            )
