import os
import zipfile

def create_zip(source_dir, output_filename):
    ignored_dirs = {
        '.git', 'venv', '.venv', 'env', '__pycache__', '.pytest_cache', 
        '.mypy_cache', '.idea', '.vscode', 'data', 'logs', 'docker-volumes',
        'build', 'dist', 'htmlcov', 'venv1'
    }
    ignored_exts = {'.pyc', '.pyo', '.db', '.sqlite3', '.env', '.coverage'}
    ignored_files = {'.env', '.DS_Store', 'Thumbs.db', 'run_output.txt', 'create_shareable_zip.py'}

    with zipfile.ZipFile(output_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            # Mutate dirs in-place to skip ignored directories
            dirs[:] = [d for d in dirs if d not in ignored_dirs and not d.endswith('.egg-info') and not d.startswith('venv')]

            for file in files:
                if file in ignored_files or any(file.endswith(ext) for ext in ignored_exts) or 'accessKeys' in file or 'access_keys' in file or file.startswith('='):
                    continue
                file_path = os.path.join(root, file)
                # Create relative path for zip architecture
                arcname = os.path.relpath(file_path, source_dir)
                zipf.write(file_path, arcname)

if __name__ == '__main__':
    source_dir = os.path.abspath('.')
    zip_name = 'agentic_sdlc_assistant_shareable.zip'
    output_filename = os.path.join(os.path.dirname(source_dir), zip_name)
    create_zip(source_dir, output_filename)
    print(f"Successfully created: {output_filename}")
