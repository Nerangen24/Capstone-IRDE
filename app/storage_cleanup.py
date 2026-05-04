from pathlib import Path
import shutil
import json

def reset_storage():
    for folder in ["data", "intents"]:
        path = Path(folder)

        if path.exists():
            shutil.rmtree(path)

        path.mkdir(parents=True, exist_ok=True)

    # ✅ recreate usage file explicitly
    usage_file = Path("intents/usage_store.json")
    usage_file.write_text(json.dumps({}))