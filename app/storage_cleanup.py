import os
import shutil
from app.config import settings
def reset_storage():
    data_dir = settings.DATA_DIR
    if os.path.exists(data_dir):
        shutil.rmtree(data_dir)
    os.makedirs(data_dir, exist_ok=True)