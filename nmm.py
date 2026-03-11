r"""Functions for the anomalous magnetic moments of leptons"""

import flavio
from math import sqrt, pi


def munu(wc_obj, par):
    r"""Magnetic moment of Neutrino`,
    $mu_nu$."""
    scale = 91
    wc = wc_obj.get_wc(sector='dB=dL=0', scale=scale, par=par, eft='nuSMEFT', basis='Warsaw')
    GF = par['GF']
    vH = 1/sqrt(sqrt(2)*GF)
    alp_e =  1/137
    e = sqrt(4*pi* alp_e)
    munu = sqrt(2)*e*vH*(wc['nB_11']+ wc['nW_11'])
    return munu.real # should it be real?

_obs_name = "nMM"
_obs = flavio.classes.Observable(name=_obs_name)
_obs.set_description(r"mu_nu")
_obs.tex = r"$\mu_\nu$"
_obs.add_taxonomy(r'Process : Magnetic Moment of Neutrino')
flavio.classes.Prediction(_obs_name, munu)
