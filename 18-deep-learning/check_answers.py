import torch
from math import tanh,log
import json
from pathlib import Path

def main():
    torch.set_num_threads(1)
    checks={}
    assert 4*2+1==9 and 5*2+1==11
    matrix=torch.tensor([[1.,-1.],[1.,1.]])
    assert torch.relu(torch.tensor([[2.,1.]])@matrix).tolist()==[[3.,0.]]
    assert torch.relu(torch.tensor([[1.,3.]])@matrix).tolist()==[[4.,2.]]
    assert torch.sigmoid(torch.tensor(0.)).item()==.5
    assert torch.nn.functional.leaky_relu(torch.tensor(-1.),negative_slope=.1).item()==torch.tensor(-.1).item()
    checks["forward_and_activations"]="passed"
    for input_value,weight,target,expected in [(2.,2.,3.,4.),(2.,1.,3.,-4.)]:
        w=torch.tensor(weight,dtype=torch.float64,requires_grad=True)
        loss=(input_value*w-target)**2
        loss.backward()
        assert w.grad.item()==expected
    logits=torch.tensor([[2.,2.]],dtype=torch.float64)
    ce=torch.nn.CrossEntropyLoss()(logits,torch.tensor([0],dtype=torch.long))
    assert abs(ce.item()-log(2))<1e-12
    bce=torch.nn.BCEWithLogitsLoss()(torch.tensor([0.],dtype=torch.float64),torch.tensor([0.],dtype=torch.float64))
    assert abs(bce.item()-log(2))<1e-12
    assert abs((3*(2-.05*6)-5)**2-.01)<1e-12
    assert abs((3*(2-.2*6)-5)**2-6.76)<1e-12
    checks["autograd_and_loss_interfaces"]="passed"
    assert 2/(8+8)==.125 and 2/8==.25
    assert torch.allclose(torch.nn.functional.layer_norm(torch.tensor([[2.,4.]]),(2,)),torch.tensor([[-1.,1.]]),atol=1e-5)
    assert torch.equal(torch.nn.functional.layer_norm(torch.tensor([[5.,5.]]),(2,)),torch.zeros((1,2)))
    assert .5*6==.25*12==3
    x=torch.tensor([1.,2.,3.]);target=2*x
    a=torch.tensor(0.,requires_grad=True);((a*x-target)**2).mean().backward()
    b=torch.tensor(0.,requires_grad=True)
    for value,answer in zip(x,target):((b*value-answer)**2/3).backward()
    assert torch.allclose(a.grad,b.grad,atol=1e-6)
    checks["normalization_dropout_accumulation"]="passed"
    signal=torch.tensor([[[2.,4.,6.,8.]]]);kernel=torch.tensor([[[1.,0.,-1.]]])
    assert torch.equal(torch.nn.functional.conv1d(signal,kernel),torch.tensor([[[-4.,-4.]]]))
    assert torch.equal(torch.nn.functional.conv1d(signal,-kernel),torch.tensor([[[4.,4.]]]))
    reverse=tanh(1+.5*tanh(2))
    assert abs(reverse-.901845)<.0001
    gru=torch.nn.GRU(1,4,num_layers=2,bidirectional=True,batch_first=True)
    output,state=gru(torch.ones((2,5,1)))
    assert output.shape==(2,5,8) and state.shape==(4,2,4)
    q=torch.eye(2);weights=torch.softmax(q@q.T/(2**.5),dim=-1)
    assert weights[0,1]>0
    checks["convolution_recurrence_attention"]="passed"
    assert ((torch.tensor([2.,6.])-4)**2).mean().item()==4
    adjacency=torch.tensor([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]])
    mean=(adjacency+torch.eye(3))/(adjacency.sum(1,keepdim=True)+1)
    assert torch.allclose(mean@torch.tensor([[2.],[4.],[8.]]),torch.tensor([[3.],[14/3],[6.]]))
    assert torch.allclose((adjacency/adjacency.sum(1,keepdim=True))@torch.tensor([[1.],[2.],[4.]]),torch.tensor([[2.],[2.5],[2.]]))
    assert 4*2==8
    embed=torch.tensor([[1.,0.],[0.,1.],[0.,0.]])
    assert torch.cat([torch.tensor([5.]),embed[0]]).tolist()==[5.,1.,0.]
    assert torch.cat([torch.tensor([1.]),embed[2]]).tolist()==[1.,0.,0.]
    checks["representation_graph_transfer"]="passed"
    (Path(__file__).parent/"quiz-checks.json").write_text(json.dumps(checks,indent=2),encoding="utf-8")
    print("PASS",len(checks),"neural task/retry calculation and interface groups")
if __name__=="__main__":
    main()
