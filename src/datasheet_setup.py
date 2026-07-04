from pathlib import Path
import numpy as np

DATA_DIR = Path("/home/adina/Downloads/temp_work/Licenta/SCA_Project/data")


def _get_existing_datasets(label="dataset"):
    if not DATA_DIR.exists():
        return []
    return sorted(
        [d for d in DATA_DIR.iterdir() if d.is_dir() and d.name.startswith(f"{label}_")]
    )


def _next_dataset_name(label="dataset"):
    datasets = _get_existing_datasets(label)
    if not datasets:
        return f"{label}_001"
    
    last = datasets[-1].name
    idx = int(last.split("_")[-1])
    return f"{label}_{idx+1:03d}"


def create_new_dataset(label="dataset"):
    DATA_DIR.mkdir(exist_ok=True)

    name = _next_dataset_name(label)
    dataset_dir = DATA_DIR / name
    dataset_dir.mkdir()
 
    key = np.random.randint(0, 256, 16, dtype=np.uint8)
    np.save(dataset_dir / "fixed_key.npy", key)

    return dataset_dir, key


def load_unmasked_dataset():
 
    datasets = _get_existing_datasets("unmasked")
    if not datasets:
        raise RuntimeError("No existing unmasked dataset found")

    dataset_dir = datasets[-1]
    key = np.load(dataset_dir / "fixed_key.npy")

    return dataset_dir, key


def load_masked_dataset():
 
    datasets = _get_existing_datasets("masked")
    if not datasets:
        raise RuntimeError("No existing masked dataset found")

    dataset_dir = datasets[-1]
    key = np.load(dataset_dir / "fixed_key.npy")

    return dataset_dir, key


def load_dataset_file(dataset_dir):
    return dataset_dir / "traces.npz"