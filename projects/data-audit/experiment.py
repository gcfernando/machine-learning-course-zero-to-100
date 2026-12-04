"""Audit randomized units through assignment, exposure logging and outcome."""
from collections import Counter

def inspect(name,n_a,n_b,missing_from_b=0):
    # Both arms receive the identical experience in this diagnostic.
    assignments={f"{arm}{i}":arm for arm,n in (("A",n_a),("B",n_b)) for i in range(n)}
    exposure=list(assignments)
    if missing_from_b:
        del exposure[-missing_from_b:]
    outcomes={key:int(int(key[1:])%5==0) for key in exposure}
    assert len(set(exposure))==len(exposure)
    assert set(outcomes)<=set(exposure)<=set(assignments)
    assigned=Counter(assignments.values())
    exposed=Counter(assignments[key] for key in exposure)
    success=Counter(assignments[key] for key,value in outcomes.items() if value)
    expected=len(assignments)/2
    chi_square=sum((assigned[arm]-expected)**2/expected for arm in ("A","B"))
    # Predeclared 1-df Pearson threshold, approximately 0.001 significance.
    reliable=chi_square<10.828 and assigned==exposed
    print(name, "assigned",assigned["A"],assigned["B"],"exposed",exposed["A"],exposed["B"],
          "successes",success["A"],success["B"],"eligible",reliable)
    return chi_square,reliable

if __name__=="__main__":
    assert inspect("A/A control",500,500)==(0,True)
    statistic,usable=inspect("Assignment mismatch",620,380)
    assert abs(statistic-57.6)<1e-10 and not usable
    assert inspect("Exposure loss",500,500,100)==(0,False)
