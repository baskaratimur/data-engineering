import subprocess


truncate_command = [
    'psql',
    '-h', 'destination_postgres',
    '-U', 'user',
    '-d', 'destination_db',
    '-c', 'TRUNCATE TABLE job, manusia RESTART IDENTITY CASCADE;'
]
subprocess.run(truncate_command, env={'PGPASSWORD': 'password'}, check=True)

dump_command = [
    'pg_dump',
    '-h', 'host.docker.internal',
    '-U', 'postgres',
    '-d', 'postgres',
    '-f', 'data_dump.sql',
    '-w'
]
subprocess.run(dump_command, env={'PGPASSWORD': 'Jejakin2023!'}, check=True)


load_command = [
    'psql', 
    '-h', 'destination_postgres',
    '-U', 'user',
    '-d', 'destination_db',
    '-a', '-f', 'data_dump.sql'
]
subprocess.run(load_command, env={'PGPASSWORD': 'password'}, check=True)