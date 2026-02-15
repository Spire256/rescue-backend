
import os

def create_init_files(root_dir):
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Skip venv, migrations, __pycache__
        if any(skip in dirpath for skip in ['venv', '__pycache__', 'migrations', '.git']):
            continue
        
        # Check if it's a Python package directory
        if any(f.endswith('.py') for f in filenames):
            init_file = os.path.join(dirpath, '__init__.py')
            if not os.path.exists(init_file):
                with open(init_file, 'w') as f:
                    f.write('"""Package initialization."""\n')
                print(f"Created: {init_file}")

if __name__ == '__main__':
    create_init_files('apps')
    create_init_files('config')
    create_init_files('core')
    create_init_files('services')
    print("Done!")