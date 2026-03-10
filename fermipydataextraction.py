from fermipy.gtanalysis import GTAnalysis
gta=GTAnalysis('fermiconfig.yaml', logging={'verbosity': 3})
gta.setup()
gta.compute_psf(overwrite=True)
gta.compute_drm(edisp_bins=0, overwrite=True) # this creates the energy dispersion matrix