"""Run an offline DVC data-version restoration and a local MLflow experiment."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

os.environ["DVC_NO_ANALYTICS"] = "1"
os.environ["MLFLOW_ENABLE_TELEMETRY"] = "false"

import mlflow
from mlflow.tracking import MlflowClient


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dvc(directory, *args):
    env = dict(os.environ, DVC_SITE_CACHE_DIR=str(directory.parent / 'site-cache'),
               DVC_SYSTEM_CONFIG_DIR=str(directory.parent / 'system-config'),
               DVC_GLOBAL_CONFIG_DIR=str(directory.parent / 'user-config'))
    result = subprocess.run([sys.executable, '-m', 'dvc', *args], cwd=directory,
                            env=env, capture_output=True, text=True, timeout=180)
    if result.returncode:
        raise RuntimeError(f'DVC {args} failed: {result.stderr} {result.stdout}')



def run(work):
    data = work / "data"
    data.mkdir()
    dvc(data, "init", "--no-scm")
    records = data / "durations.csv"
    records.write_bytes(b"minutes\n2\n4\n6\n")
    dvc(data, "add", records.name)
    metadata = records.with_suffix(".csv.dvc")
    first_pointer, first_digest = metadata.read_bytes(), digest(records)
    records.write_bytes(b"minutes\n2\n4\n9\n")
    dvc(data, "add", records.name)
    revised_pointer, revised_digest = metadata.read_bytes(), digest(records)
    assert first_pointer != revised_pointer and first_digest != revised_digest
    metadata.write_bytes(first_pointer)
    dvc(data, "checkout", "--force", metadata.name)
    assert digest(records) == first_digest

    database = work / "runs.db"
    mlflow.set_tracking_uri("sqlite:///" + database.as_posix())
    client = MlflowClient()
    experiment = client.create_experiment("duration-baselines", artifact_location=(work/"artifacts").as_uri())
    # Freeze a training-only mean before opening the separate validation results.
    fitting = [float(t) for t in records.read_text().splitlines()[1:]]
    prediction = sum(fitting) / len(fitting)
    with mlflow.start_run(experiment_id=experiment) as run_info:
        mlflow.log_param("training_data_sha256", first_digest)
        mlflow.log_param("method", "training-mean")
        mlflow.log_metric("validation_mae", sum(abs(t-prediction) for t in [4.,8.])/2)
        mlflow.log_dict({"mean": prediction, "units": "minutes"}, "model.json")
        run_id = run_info.info.run_id
    reloaded = client.get_run(run_id)
    assert reloaded.data.metrics["validation_mae"] == 2.
    assert reloaded.data.params["training_data_sha256"] == digest(records)
    download = work / "download"
    download.mkdir()
    artifact = Path(client.download_artifacts(run_id, "model.json", str(download)))
    assert json.loads(artifact.read_bytes()) == {"mean": 4., "units": "minutes"}
    metadata.write_bytes(revised_pointer)
    dvc(data, "checkout", "--force", metadata.name)
    assert digest(records) == revised_digest
    revised = [float(t) for t in records.read_text().splitlines()[1:]]
    assert sum(revised)/len(revised) == 5.
    return {"original_mean":prediction,"new_mean":5.,"logged_mae":2.,"restored_original":True,
            "restored_revision":True,"artifact_reloaded":True}


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == '--worker':
        print(json.dumps(run(Path(sys.argv[2])), sort_keys=True))
    else:
        # The tracking library keeps pooled SQLite connections until process exit.
        with tempfile.TemporaryDirectory() as work:
            subprocess.run([sys.executable, __file__, '--worker', work], check=True)
