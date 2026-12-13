"""Independent checks for newly narrated boundary cases and worked arithmetic."""
import math
import numpy as np
from scipy.stats import t


def test_projection_trace_has_orthogonal_residual():
    x=np.array([1.,2.]); w=np.array([3.,4.])
    projection=np.array([33/25,44/25])
    residual=np.array([-8/25,6/25])
    np.testing.assert_allclose(projection+residual,x)
    assert abs(w@residual)<1e-14
    # Orthogonal perturbations cannot improve the projected squared error.
    for shift in [-.1,.1]:
        assert np.sum((x-(projection+shift*w))**2)>np.sum(residual**2)


def test_joint_hessian_perturbation_includes_mixed_term():
    loss=lambda x,y:x*x+x*y+2*y*y
    assert math.isclose(loss(1.1,2.1),12.34)
    assert math.isclose(loss(1.1,2.1)-loss(1,2),1.3+.04)


def test_optimization_boundary_rate_oscillates():
    parameter=0.; history=[]
    for _ in range(4):
        parameter=parameter-1.*2*(parameter-3)
        history.append(parameter)
    assert history==[6.,0.,6.,0.]


def test_changed_target_reverses_full_squared_loss_gradient():
    prediction=1.*2.+1.
    assert (prediction-5)**2==(prediction-1)**2==4
    assert [2*(prediction-1)*2,2*(prediction-1)]==[8.,4.]


def test_broadcast_trace_counts_nine_comparisons():
    wrong=np.array([1.,2.,3.])-np.array([[1.],[2.],[4.]])
    np.testing.assert_array_equal(wrong,[[0,1,2],[-1,0,1],[-3,-2,-1]])
    assert np.sum(wrong**2)==21


def test_confidence_interval_rounded_endpoints_and_width():
    critical=t.ppf(.975,24)
    interval=np.array([10-critical*.4,10+critical*.4])
    np.testing.assert_allclose(interval,[9.1744,10.8256],atol=.0001)
    assert t.ppf(.995,24)>critical


def test_reverse_kl_is_positive_and_different():
    p=np.array([.5,.5]);q=np.array([.75,.25])
    forward=np.sum(p*np.log(p/q)); reverse=np.sum(q*np.log(q/p))
    assert math.isclose(reverse,.13081203594113697)
    assert 0<reverse<forward


def test_svd_rank_energy_trace():
    original=np.array([[3.,0.],[0.,1.],[0.,0.]])
    u,s,vt=np.linalg.svd(original,full_matrices=False)
    errors=[np.sum((original-(u[:,:k]*s[:k])@vt[:k,:])**2) for k in range(3)]
    np.testing.assert_allclose(errors,[10,1,0])
