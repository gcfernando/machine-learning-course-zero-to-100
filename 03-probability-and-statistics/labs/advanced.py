"""Run from the course root with requirements-review.txt installed."""
import json
from itertools import product
import numpy as np
from scipy import stats

def distribution_guide():
    # The values are expectations of declared random variables.
    models={
        "one success indicator":stats.bernoulli(.25),
        "successes in ten independent tries":stats.binom(10,.25),
        "events per hour":stats.poisson(3),
        "tries until first success":stats.geom(.25),
        "position in a four-metre interval":stats.uniform(0,4),
        "symmetric measurement error":stats.norm(0,2),
        "waiting time at rate two per hour":stats.expon(scale=.5),
        "wait for three events at rate two per hour":stats.gamma(3,scale=.5),
        "unknown success probability":stats.beta(2,3),
        "standardized mean under estimated variance":stats.t(df=6),
        "sum of four squared independent standard normal variables":stats.chi2(4)}
    # Day categories have no natural numerical distance; counts do.
    return dict(means={name:float(model.mean()) for name,model in models.items()},
                category_probabilities=[.2,.3,.5],expected_category_counts=stats.multinomial(10,[.2,.3,.5]).mean().tolist(),
                multivariate_normal_covariance=[[4,1],[1,2]])

def transform():
    # X is uniform on [0,2]; Y=X squared. F_Y(y)=sqrt(y)/2 on [0,4].
    y=1
    return dict(cdf_y_at_one=np.sqrt(y)/2,pdf_y_at_one=1/(4*np.sqrt(y)),
                x_cov_y=float(np.cov([1,2,3],[2,4,6],ddof=0)[0,1]))
def descriptive():
    x=[1,2,3,4,15];y=[2,4,6,8,9]
    return dict(quartiles=np.quantile(x,[.25,.5,.75]).tolist(),sd=np.std(x),
                skewness=stats.skew(x),excess_kurtosis=stats.kurtosis(x),
                pearson=stats.pearsonr(x,y).statistic,spearman=stats.spearmanr(x,y).statistic,
                kendall=stats.kendalltau(x,y).statistic)
def tests():
    a=[4,5,7,9,10]; b=[3,3,4,6,7]
    return dict(welch_t=stats.ttest_ind(a,b,equal_var=False).pvalue,
                two_sample_rank=stats.mannwhitneyu(a,b).pvalue,
                distribution_equality=stats.ks_2samp(a,b,method="asymp").pvalue,
                three_group_anova=stats.f_oneway(a,b,[6,8,8,9,9]).pvalue,
                categorical_independence=stats.chi2_contingency([[20,30],[35,15]],correction=False).pvalue,
                bonferroni_cutoff=.05/3,
                bh_adjusted=stats.false_discovery_control([.008,.025,.40]).tolist())
def resampling():
    rng=np.random.default_rng(42)
    # Each row represents a depot; columns are repeated shifts inside it.
    depots=np.array([[1,1],[7,7],[10,10]],dtype=float)
    cluster=[depots[rng.integers(0,3,size=3)].mean() for _ in range(500)]
    row=[rng.choice(depots.flatten(),6).mean() for _ in range(500)]
    before=np.array([4,8,12,16]);after=np.array([3,5,10,14])
    differences=before-after
    paired=[rng.choice(differences,4).mean() for _ in range(500)]
    # Under a sharp null and randomized label swaps inside each pair, signs can flip.
    permutations=[abs(np.mean(differences*signs)) for signs in product([-1,1],repeat=4)]
    return dict(bootstrap_sd_cluster=np.std(cluster),bootstrap_sd_row=np.std(row),
                paired_percentile_interval=np.quantile(paired,[.025,.975]).tolist(),
                exact_two_sided_p=np.mean(np.array(permutations)>=abs(differences.mean())))
def design():
    # Approximation for difference between two independent group means.
    sigma=4; change=2
    n=int(np.ceil(2*((stats.norm.ppf(.975)+stats.norm.ppf(.8))*sigma/change)**2))
    return dict(required_independent_units_per_arm=n,minimum_effect_minutes=change,sd_minutes=sigma)
def causal():
    # Stratum sizes differ by treatment. Both training groups reduce error within stratum.
    counts=[(10,100,3,20),(6,20,28,80)] # trained errors/jobs, untrained errors/jobs
    w=[120/220,100/220]
    observed=16/120-31/100
    adjusted=sum(weight*(te/tn-ue/un) for weight,(te,tn,ue,un) in zip(w,counts))
    # Counterfactual means via inverse propensity weighting over all 220 jobs.
    weighted_t=sum(te/(tn/(tn+un)) for te,tn,ue,un in counts)/220
    weighted_u=sum(ue/(un/(tn+un)) for te,tn,ue,un in counts)/220
    assert np.isclose(adjusted,weighted_t-weighted_u)
    return dict(crude_difference=observed,standardized_difference=adjusted,ipw_difference=weighted_t-weighted_u)
if __name__=="__main__":
    report={f.__name__:f() for f in (distribution_guide,transform,descriptive,tests,resampling,design,causal)}
    assert report["design"]["required_independent_units_per_arm"]==63
    assert report["resampling"]["exact_two_sided_p"]==.125
    print(json.dumps(report,indent=2))
