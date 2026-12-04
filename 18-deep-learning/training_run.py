from copy import deepcopy
import hashlib
import json
from pathlib import Path
import torch

def main():
    torch.set_num_threads(1)
    torch.manual_seed(7)
    dtype=torch.float64
    training_x=torch.tensor([[-1.],[0.],[1.]],dtype=dtype)
    training_y=2*training_x+1
    development_x=torch.tensor([[-.5],[.5]],dtype=dtype)
    development_y=2*development_x+1
    model=torch.nn.Linear(1,1,dtype=dtype)
    optimizer=torch.optim.SGD(model.parameters(),lr=.1)
    best_error=float("inf")
    best_state=None
    log=[]
    for epoch in range(120):
        model.train()
        optimizer.zero_grad()
        predicted=model(training_x)
        assert predicted.shape==training_y.shape and predicted.dtype==dtype
        training_loss=((predicted-training_y)**2).mean()
        training_loss.backward()
        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
        gradient_norm=sum(float((p.grad**2).sum()) for p in model.parameters())**.5
        optimizer.step()
        model.eval()
        with torch.no_grad():
            development_error=float(torch.abs(model(development_x)-development_y).mean())
        if development_error<best_error:
            best_error=development_error
            best_state=deepcopy(model.state_dict())
        if epoch in [0,19,59,119]:
            log.append(dict(epoch=epoch+1,training_mse=float(training_loss),gradient_norm=gradient_norm,development_mae=development_error))
    assert best_state is not None and best_error<1e-6
    model.load_state_dict(best_state)
    model.eval()
    artifact=dict(version="tiny-linear-v1",dtype="float64",weight=best_state["weight"].tolist(),bias=best_state["bias"].tolist(),seed=7)
    folder=Path(__file__).parent/"evidence"
    folder.mkdir(exist_ok=True)
    path=folder/"approved-model.json"
    payload=json.dumps(artifact,sort_keys=True).encode("utf-8")
    path.write_bytes(payload)
    approved_digest=hashlib.sha256(payload).hexdigest()
    saved=path.read_bytes()
    assert hashlib.sha256(saved).hexdigest()==approved_digest
    state=json.loads(saved)
    assert state["version"]=="tiny-linear-v1" and state["dtype"]=="float64"
    reloaded=torch.nn.Linear(1,1,dtype=dtype)
    reloaded.load_state_dict({"weight":torch.tensor(state["weight"],dtype=dtype),"bias":torch.tensor(state["bias"],dtype=dtype)})
    reloaded.eval()
    probes=torch.tensor([[-.75],[.25],[2.]],dtype=dtype)
    with torch.no_grad():
        original=model(probes)
        restored=reloaded(probes)
    assert torch.equal(original,restored)
    # Evaluation mode and recording are independent settings.
    dropout=torch.nn.Dropout(.5)
    dropout.train()
    with torch.no_grad():
        assert dropout.training
    dropout.eval()
    assert torch.equal(dropout(torch.ones(4)),torch.ones(4))
    report=dict(status="passed",torch=torch.__version__,device="cpu",dtype=str(dtype),seed=7,epochs=120,selected_development_mae=best_error,probes=probes.tolist(),predictions=restored.tolist(),artifact_sha256=approved_digest,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),log=log,checks=["finite_gradients","shape_and_dtype","tiny_batch_fit","development_checkpoint","numeric_artifact_digest","exact_reload_parity","eval_mode_separate_from_no_grad"])
    (folder/"training-run.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("PASS CPU training, selected checkpoint, gradient checks and exact trusted reload parity")
if __name__=="__main__":
    main()
