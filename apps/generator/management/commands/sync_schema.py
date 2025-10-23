"""
Django management command to sync schema with Supabase
"""
from django.core.management.base import BaseCommand, CommandError
from apps.generator.schema_sync import SchemaSyncManager


class Command(BaseCommand):
    help = 'Sync Django models with Supabase schema'

    def add_arguments(self, parser):
        parser.add_argument(
            '--sync-users',
            action='store_true',
            help='Sync Django users to CustomUser model',
        )
        parser.add_argument(
            '--sync-all',
            action='store_true',
            help='Sync all data from legacy models to new models',
        )
        parser.add_argument(
            '--status',
            action='store_true',
            help='Show synchronization status',
        )
        parser.add_argument(
            '--validate',
            action='store_true',
            help='Validate schema match',
        )
        parser.add_argument(
            '--create-sample',
            action='store_true',
            help='Create sample data for testing',
        )

    def handle(self, *args, **options):
        try:
            sync_manager = SchemaSyncManager()
        except Exception as e:
            raise CommandError(f'Failed to initialize sync manager: {str(e)}')

        # Show status
        if options['status']:
            self.stdout.write('📊 Synchronization Status:')
            status = sync_manager.get_sync_status()
            
            self.stdout.write(f'  Django Users: {status["django_users"]}')
            self.stdout.write(f'  Custom Users: {status["custom_users"]}')
            self.stdout.write(f'  Generations: {status["generations"]}')
            
            if status['users_synced']:
                self.stdout.write(self.style.SUCCESS('  ✅ Users synced'))
            else:
                self.stdout.write(self.style.WARNING('  ⚠️  Users not synced'))
            
            if status['generations_synced']:
                self.stdout.write(self.style.SUCCESS('  ✅ Generations synced'))
            else:
                self.stdout.write(self.style.WARNING('  ⚠️  Generations not synced'))

        # Validate schema
        if options['validate']:
            self.stdout.write('🔍 Validating schema match...')
            validation = sync_manager.validate_schema_match()
            
            if validation['valid']:
                self.stdout.write(self.style.SUCCESS('✅ Schema validation passed!'))
            else:
                self.stdout.write(self.style.ERROR('❌ Schema validation failed:'))
                for issue in validation['issues']:
                    self.stdout.write(f'  - {issue}')

        # Sync users
        if options['sync_users']:
            self.stdout.write('👥 Syncing users...')
            count = sync_manager.sync_users_to_supabase()
            self.stdout.write(
                self.style.SUCCESS(f'✅ Synced {count} users')
            )

        # Sync all
        if options['sync_all']:
            self.stdout.write('🔄 Syncing all data...')
            result = sync_manager.sync_all_data()
            self.stdout.write(
                self.style.SUCCESS(
                    f'✅ Sync completed! Users: {result["users_synced"]}, '
                    f'Generations: {result["generations_synced"]}'
                )
            )

        # Create sample data
        if options['create_sample']:
            self.stdout.write('🧪 Creating sample data...')
            result = sync_manager.create_sample_data()
            self.stdout.write(
                self.style.SUCCESS('✅ Sample data created')
            )

        # If no specific action was requested, show help
        if not any([options['sync_users'], options['sync_all'], 
                   options['status'], options['validate'], 
                   options['create_sample']]):
            self.stdout.write(
                self.style.WARNING(
                    'No action specified. Available options:\n'
                    '  --status          Show sync status\n'
                    '  --validate        Validate schema match\n'
                    '  --sync-users      Sync Django users to CustomUser\n'
                    '  --sync-all        Sync all data\n'
                    '  --create-sample   Create sample data for testing\n'
                    '\nUse --help for more information.'
                )
            )