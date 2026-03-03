import os
import shutil
import subprocess
import yaml
import zipfile
from datetime import date
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("code_archiver")

# Step 1: Read config.yaml
log.info("Reading configuration from config.yaml")
CONFIG_PATH = os.path.join(os.path.dirname(__file__), '../config/config.yaml')
with open(CONFIG_PATH, 'r') as f:
    config = yaml.safe_load(f)

repo_list = config.get('repo_list', [])
archive_location = config.get('archive_location', 'data')
use_archive_date = config.get('use_archive_date', False)

# Step 2: Create data/temp directory
TEMP_DIR = os.path.join(archive_location, 'temp')
log.info(f"Creating temporary directory at {TEMP_DIR}")
os.makedirs(TEMP_DIR, exist_ok=True)

# Step 3: Clone all repos
cloned_dirs = []
for repo_url in repo_list:
    repo_name = repo_url.split('/')[-1].replace('.git', '')
    target_dir = os.path.join(TEMP_DIR, repo_name)
    log.info(f"Cloning repository {repo_url} into {target_dir}")
    subprocess.run(['git', 'clone', repo_url, target_dir], check=True)
    cloned_dirs.append(target_dir)

# Step 4: Zip every folder in temp
zip_files = []
for folder in cloned_dirs:
    zip_name = os.path.join(TEMP_DIR, os.path.basename(folder) + '.zip')
    log.info(f"Creating zip file {zip_name} from folder {folder}")
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(folder):
            for file in files:
                abs_path = str(os.path.join(root, file))
                rel_path = str(os.path.relpath(abs_path, folder))
                zipf.write(abs_path, arcname=rel_path)
    zip_files.append(zip_name)

# Step 5: Copy zip files to archive location
if use_archive_date:
    archive_date = date.today().isoformat()
    final_archive_dir = os.path.join(archive_location, archive_date)
else:
    final_archive_dir = archive_location
log.info(f"Copying zip files to archive location {final_archive_dir}")
os.makedirs(final_archive_dir, exist_ok=True)
for zip_file in zip_files:
    log.info(f"Copying {zip_file} to {final_archive_dir}")
    shutil.copy2(zip_file, os.path.join(final_archive_dir, os.path.basename(zip_file)))

# Step 6: Remove data/temp and all its contents
def handle_remove_readonly(func, path, exc_info):
    import stat
    log.warning(f"Attempting to change permissions for {path} due to deletion error.")
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception as e:
        log.error(f"Failed to remove {path}: {e}")

log.info(f"Removing temporary directory {TEMP_DIR}")
shutil.rmtree(TEMP_DIR, onerror=handle_remove_readonly)
