# Notebook CI – Latest vs Previous Run Comparison

_Generated 2026-12-28 04:06 UTC_

Workflow name: `Notebook CI - Scheduled`

## Summary

| Repository | Latest Run | Previous Run | New Failures | Resolved | Consistent Failures | Latest Fail Count |
|---|---|---|---:|---:|---:|---:|
| `spacetelescope/hellouniverse` | [#47](https://github.com/spacetelescope/hellouniverse/actions/runs/52042460943) | [#46](https://github.com/spacetelescope/hellouniverse/actions/runs/50568713723) | 0 | 0 | 1 | 1 |
| `spacetelescope/mast_notebooks` | [#69](https://github.com/spacetelescope/mast_notebooks/actions/runs/52043052147) | [#68](https://github.com/spacetelescope/mast_notebooks/actions/runs/50569176541) | 22 | 0 | 14 | 36 |
| `spacetelescope/jdat_notebooks` | [#60](https://github.com/spacetelescope/jdat_notebooks/actions/runs/52042710922) | [#59](https://github.com/spacetelescope/jdat_notebooks/actions/runs/50568896088) | 3 | 0 | 6 | 9 |
| `spacetelescope/hst_notebooks` | [#62](https://github.com/spacetelescope/hst_notebooks/actions/runs/52042822175) | [#61](https://github.com/spacetelescope/hst_notebooks/actions/runs/50569008922) | 17 | 0 | 9 | 26 |
| `spacetelescope/roman_notebooks` | [#58](https://github.com/spacetelescope/roman_notebooks/actions/runs/52042704525) | [#57](https://github.com/spacetelescope/roman_notebooks/actions/runs/50568899597) | 3 | 0 | 0 | 3 |
| `spacetelescope/jwst-pipeline-notebooks` | [#49](https://github.com/spacetelescope/jwst-pipeline-notebooks/actions/runs/52042922098) | [#48](https://github.com/spacetelescope/jwst-pipeline-notebooks/actions/runs/50569044308) | 10 | 0 | 0 | 10 |

## Per-Repository Details

## `spacetelescope/hellouniverse`

| | Run | Date | Pass | Fail | Total |
|---|---|---|---|---|---|
| **Latest** | [#47](https://github.com/spacetelescope/hellouniverse/actions/runs/52042460943) | 2026-12-27 | 5 | 1 | 6 |
| **Previous** | [#46](https://github.com/spacetelescope/hellouniverse/actions/runs/50568713723) | 2026-12-20 | 5 | 1 | 6 |

- **New failures:** 0
- **Resolved failures:** 0
- **Consistent failures:** 1

### 🔴 New Failures (0)

_No new failures_ ✅

### 🟢 Resolved Failures (0)

_No resolved failures_

### 🟡 Consistent Failures (1)

- `execute-all / process-notebooks (notebooks/hello-universe/Classifying_TESS_flares_with_CNNs/Classifying_TESS_fl...`

### ✅ Consistent Successes (5)

<details>
<summary>Click to expand</summary>

- `execute-all / process-notebooks (notebooks/hello-universe/Classifying_JWST-HST_galaxy_mergers_with_CNNs/Classif...`
- `execute-all / process-notebooks (notebooks/hello-universe/Classifying_PanSTARRS_sources_with_unsupervised_learn...`
- `execute-all / process-notebooks (notebooks/hello-universe/Estimating_TESS_rotation_periods_with_CNNs/Estimating...`
- `execute-all / process-notebooks (notebooks/hello-universe/Regressing_3D-HST_galaxy_redshift_with_decision_trees...`
- `notebooks/hello-universe/Interpreting_CNNs/Interpreting_CNNs.ipynb`

</details>


## `spacetelescope/mast_notebooks`

| | Run | Date | Pass | Fail | Total |
|---|---|---|---|---|---|
| **Latest** | [#69](https://github.com/spacetelescope/mast_notebooks/actions/runs/52043052147) | 2026-12-27 | 65 | 36 | 101 |
| **Previous** | [#68](https://github.com/spacetelescope/mast_notebooks/actions/runs/50569176541) | 2026-12-20 | 87 | 14 | 101 |

- **New failures:** 22
- **Resolved failures:** 0
- **Consistent failures:** 14

### 🔴 New Failures (22)

- `execute-all / process-notebooks (notebooks/Kepler/how_to_understand_and_manipulate_the_periodogram_of_an_oscill...`
- `execute-all / process-notebooks (notebooks/Kepler/instrumental_noise_1_data_gaps_and_quality_flags/instrumental...`
- `execute-all / process-notebooks (notebooks/Kepler/instrumental_noise_2_spurious_signals_and_time_sampling_effec...`
- `execute-all / process-notebooks (notebooks/Kepler/lightkurve_analyzing_lc_products/lightkurve_analyzing_lc_prod...`
- `execute-all / process-notebooks (notebooks/Kepler/lightkurve_analyzing_tpf_products/lightkurve_analyzing_tpf_pr...`
- `execute-all / process-notebooks (notebooks/PanSTARRS/PS1_20_query_tutorials/PS1_20q_spatial_binning/PS1_20q_spa...`
- `execute-all / process-notebooks (notebooks/interactive_data_exploration/how_to/overlay_non_roman_source_catalog...`
- `execute-all / process-notebooks (notebooks/multi_mission/galex_panstarrs_bulk_download/galex_panstarrs_bulk_dow...`
- `notebooks/HSC/HCV_API/HCV_API_demo.ipynb`
- `notebooks/HSC/HCV_CASJOBS/HCV_casjobs_demo.ipynb`
- `notebooks/HSC/HSCV3_API/hscv3_api.ipynb`
- `notebooks/HSC/HSCV3_SMC_API/hscv3_smc_api.ipynb`
- `notebooks/HSC/HSCV4_SMC_CASJOBS/hscv4_smc_casjobs.ipynb`
- `notebooks/JWST/SI_keyword_exoplanet_search/SI_keyword_exoplanet_search.ipynb`
- `notebooks/JWST/download_by_program_id/download_by_program_id.ipynb`
- `notebooks/PanSTARRS/PS1_image/PS1_image.ipynb`
- `notebooks/TESS/beginner_astroquery_dv/beginner_astroquery_dv.ipynb`
- `notebooks/TESS/interm_tess_prf_retrieve/interm_tess_prf_retrieve.ipynb`
- `notebooks/interactive_data_exploration/how_to/sync_viewers/sync_viewers.ipynb`
- `notebooks/multi_mission/cloud_data_access/cloud_data_access.ipynb`
- `notebooks/multi_mission/large_downloads/large_downloads.ipynb`
- `notebooks/multi_mission/resolve_objects/resolve_objects.ipynb`

### 🟢 Resolved Failures (0)

_No resolved failures_

### 🟡 Consistent Failures (14)

- `execute-all / process-notebooks (notebooks/IUE/exploring_UV_extinction_curves/exploring_UV_extinction_curves.ip...`
- `execute-all / process-notebooks (notebooks/Kepler/lightkurve_custom_aperture_photometry/lightkurve_custom_apert...`
- `execute-all / process-notebooks (notebooks/PanSTARRS/PS1_20_query_tutorials/PS1_20q_multiple_detection_tutorial...`
- `execute-all / process-notebooks (notebooks/PanSTARRS/PS1_20_query_tutorials/PS1_20q_query_cutouts_tutorial/PS1_...`
- `execute-all / process-notebooks (notebooks/Roman/Catalog_Access_Data_Quality_Cuts/catalog_access_data_quality_c...`
- `execute-all / process-notebooks (notebooks/interactive_data_exploration/how_to/visualize_parquet/visualize_parq...`
- `notebooks/HSC/SWEEPS_HSCV3P1/sweeps_hscv3p1.ipynb`
- `notebooks/HSC/SWEEPS_HSCV3P1_API/sweeps_hscv3p1_api.ipynb`
- `notebooks/SDSS/SDSS_SEGUE_spectra/sdss_stellar_spectra.ipynb`
- `notebooks/SDSS/eBOSS_JWST_tutorial/eBOSS_JWST_tutorial.ipynb`
- `notebooks/TESS/beginner_tess_tap_search/beginner_tess_tap_search.ipynb`
- `notebooks/TESS/making_tess_cubes_and_cutouts/making_tess_cubes_and_cutouts.ipynb`
- `notebooks/multi_mission/beginner_search/beginner_search.ipynb`
- `notebooks/multi_mission/beginner_zcut/beginner_zcut.ipynb`

### ✅ Consistent Successes (64)

<details>
<summary>Click to expand</summary>

- `execute-all / process-notebooks (notebooks/K2/removing_instrumental_noise_using_pld/removing_instrumental_noise...`
- `execute-all / process-notebooks (notebooks/Kepler/how_to_estimate_a_stars_mass_and_radius_using_asteroseismolog...`
- `execute-all / process-notebooks (notebooks/Kepler/identifying_transiting_planet_signals/identifying_transiting_...`
- `execute-all / process-notebooks (notebooks/Kepler/instrumental_noise_3_seasonal_and_detector_effects/instrument...`
- `execute-all / process-notebooks (notebooks/Kepler/instrumental_noise_4_electronic_noise/instrumental_noise_4_el...`
- `execute-all / process-notebooks (notebooks/Kepler/lightkurve_combining_multiple_quarters/lightkurve_combining_m...`
- `execute-all / process-notebooks (notebooks/Kepler/lightkurve_interactively_inspecting_TPFs_and_LCs/lightkurve_i...`
- `execute-all / process-notebooks (notebooks/Kepler/lightkurve_searching_for_data/lightkurve_searching_for_data.i...`
- `execute-all / process-notebooks (notebooks/Kepler/verifying_the_location_of_a_signal/verifying_the_location_of_...`
- `execute-all / process-notebooks (notebooks/Kepler/visualizing_periodic_signals_using_a_river_plot/visualizing_p...`
- `execute-all / process-notebooks (notebooks/MCCM/FIMS-SPEAR/hyperspectral_healpix_maps/hyperspectral_healpix_map...`
- `execute-all / process-notebooks (notebooks/PanSTARRS/PS1_20_query_tutorials/PS1_20q_filtering_tutorial/PS1_20q_...`
- `execute-all / process-notebooks (notebooks/Roman/CaSSI_Supplementary_Telemetry_Retrieval/CaSSI_SuppTelem_Retrie...`
- `execute-all / process-notebooks (notebooks/TESS/removing_scattered_light_using_regression/removing_scattered_li...`
- `execute-all / process-notebooks (notebooks/interactive_data_exploration/how_to/browse_roman_observations/browse...`
- `execute-all / process-notebooks (notebooks/interactive_data_exploration/how_to/filter_long_tables/filter_long_t...`
- `execute-all / process-notebooks (notebooks/interactive_data_exploration/how_to/inspect_long_tables/inspect_long...`
- `execute-all / process-notebooks (notebooks/interactive_data_exploration/how_to/organize_widgets/organize_widget...`
- `execute-all / process-notebooks (notebooks/interactive_data_exploration/how_to/organize_widgets_with_motorcycle...`
- `execute-all / process-notebooks (notebooks/multi_mission/catalog_access_coordinate_transformation/catalog_acces...`
- `execute-all / process-notebooks (notebooks/multi_mission/historic_quasar_observations/historic_quasar_observati...`
- `notebooks/GALEX/mis_mosaic/mis_mosaic.ipynb`
- `notebooks/HSC/HSC_TAP/HSC_TAP.ipynb`
- `notebooks/JWST/Engineering_Database_Retreival/EDB_Retrieval.ipynb`
- `notebooks/JWST/MAST_metadata_search/MAST_metadata_search.ipynb`
- `notebooks/JWST/duplication_checking/duplication_checking.ipynb`
- `notebooks/K2/Lightcurve/Lightcurve.ipynb`
- `notebooks/K2/TPF/TPF.ipynb`
- `notebooks/K2/beginner_how_to_use_ffi/beginner_how_to_use_ffi.ipynb`
- `notebooks/Kepler/creating_periodograms/creating_periodograms.ipynb`
- `notebooks/Kepler/measuring_a_rotation_period/measuring_a_rotation_period.ipynb`
- `notebooks/Kepler/plotting_catalog_over_FFI/plotting_catalog_over_FFI.ipynb`
- `notebooks/Kepler/plotting_dvts/plotting_dvts.ipynb`
- `notebooks/Kepler/plotting_images_from_tpf/plotting_images_from_tpf.ipynb`
- `notebooks/Kepler/plotting_lightcurves/plotting_lightcurves.ipynb`
- `notebooks/PanSTARRS/PS1_DR2_TAP/PS1_DR2_TAP.ipynb`
- `notebooks/PanSTARRS/PS1_query_chunking/PS1_query_chunking.ipynb`
- `notebooks/Roman/CaSSI_RITA_Retrieval/CaSSI_RITA_Retrieval.ipynb`
- `notebooks/Roman/Engineering_Database_Retrieval/EDB_Retrieval.ipynb`
- `notebooks/Roman/MAST_metadata_search/MAST_metadata_search.ipynb`
- `notebooks/Roman/first-images/first-images.ipynb`
- `notebooks/SDSS/APOGEE_TESS_tutorial/APOGEE_TESS_tutorial.ipynb`
- `notebooks/SDSS/MaNGA_HST_tutorial/MaNGA_HST_tutorial.ipynb`
- `notebooks/SDSS/SDSS_LEGACY_IMAGING_cmd/cmd_diagram.ipynb`
- `notebooks/SDSS/SDSS_LEGACY_IMAGING_galaxy_morphology/galaxy_morphology.ipynb`
- `notebooks/SDSS/eBOSS_HST_hubbles_law/hubbles_law.ipynb`
- `notebooks/TESS/asteroid_rotation/asteroid_rotation.ipynb`
- `notebooks/TESS/beginner_how_to_use_dvt/beginner_how_to_use_dvt.ipynb`
- `notebooks/TESS/beginner_how_to_use_ffi/beginner_how_to_use_ffi.ipynb`
- `notebooks/TESS/beginner_how_to_use_lc/beginner_how_to_use_lc.ipynb`
- `notebooks/TESS/beginner_how_to_use_tp/beginner_how_to_use_tp.ipynb`
- `notebooks/TESS/beginner_tess_exomast/beginner_tess_exomast.ipynb`
- `notebooks/TESS/beginner_tesscut_astroquery/beginner_tesscut_astroquery.ipynb`
- `notebooks/TESS/beginner_tic_search_hd209458/beginner_tic_search_hd209458.ipynb`
- `notebooks/TESS/beginner_tour_lc_tp/beginner_tour_lc_tp.ipynb`
- `notebooks/TESS/interm_gi_query/interm_gi_query.ipynb`
- `notebooks/TESS/interm_tasoc_lc/interm_tasoc_lc.ipynb`
- `notebooks/TESS/interm_tesscut_dss_overlay/interm_tesscut_dss_overlay.ipynb`
- `notebooks/TESS/interm_tesscut_requests/interm_tesscut_requests.ipynb`
- `notebooks/Visualizations/mast_sky/mast_sky.ipynb`
- `notebooks/multi_mission/display_footprints/display_footprints.ipynb`
- `notebooks/multi_mission/missions_mast_search/missions_mast_search.ipynb`
- `notebooks/multi_mission/subscriptions/subscriptions.ipynb`
- `notebooks/multi_mission/wildcard_searches/wildcard_searches.ipynb`

</details>

### ➕ Only in Latest Run (1)

- `notebooks/TESS/asteroid_rotation/asteroid_rotation_solutions.ipynb` (success)

### ➖ Only in Previous Run (1)

- `notebooks/TESS/asteroid_rotation/asteroid_rotation_soutions.ipynb` (success)


## `spacetelescope/jdat_notebooks`

| | Run | Date | Pass | Fail | Total |
|---|---|---|---|---|---|
| **Latest** | [#60](https://github.com/spacetelescope/jdat_notebooks/actions/runs/52042710922) | 2026-12-27 | 39 | 9 | 48 |
| **Previous** | [#59](https://github.com/spacetelescope/jdat_notebooks/actions/runs/50568896088) | 2026-12-20 | 42 | 6 | 48 |

- **New failures:** 3
- **Resolved failures:** 0
- **Consistent failures:** 6

### 🔴 New Failures (3)

- `execute-all / process-notebooks (notebooks/NIRCam/NIRCam_WFSS_simulating_spectra/Simulating_WFSS_spectra_CRDS.i...`
- `notebooks/NIRCam/NIRCam_claw_detection/nircam_claw_detection.ipynb`
- `notebooks/NIRSpec/NIRSpec_NSClean/FS_NSClean_example.ipynb`

### 🟢 Resolved Failures (0)

_No resolved failures_

### 🟡 Consistent Failures (6)

- `notebooks/MIRI/psf_photometry/miri_photutils.ipynb`
- `notebooks/MIRI/psf_photometry/miri_spacephot.ipynb`
- `notebooks/NIRCam/psf_photometry_with_space_phot/nircam_spacephot.ipynb`
- `notebooks/NIRSpec/IFU_cube_continuum_fit/NGC4151_FeII_ContinuumFit.ipynb`
- `notebooks/cross_instrument/photometry_extragalactic/photutils_example.ipynb`
- `notebooks/cross_instrument/rgb_imviz/imviz_rgb_carina.ipynb`

### ✅ Consistent Successes (39)

<details>
<summary>Click to expand</summary>

- `execute-all / process-notebooks (notebooks/NIRCam/NIRCam_PSF-matched_photometry/NIRCam_PSF_matched_multiband_ph...`
- `execute-all / process-notebooks (notebooks/NIRCam/NIRCam_WFSS_Box_extraction/BoxExtraction_using_Grismconf_CRDS...`
- `execute-all / process-notebooks (notebooks/NIRISS/NIRISS_WFSS_postpipeline/01_Combine_and_normalize_1D_spectra....`
- `execute-all / process-notebooks (notebooks/NIRISS/NIRISS_WFSS_postpipeline/03_Spatially_resolved_emission_line_...`
- `execute-all / process-notebooks (notebooks/NIRSpec/extract_fixedslit_from_mos_ifu/extract_fixedslit_from_mos_if...`
- `execute-all / process-notebooks (notebooks/NIRSpec/transit_spectroscopy_notebook/Exoplanet_Transmission_Spectra...`
- `execute-all / process-notebooks (notebooks/cross_instrument/background_estimation_imaging/Imaging_Sky_Backgroun...`
- `execute-all / process-notebooks (notebooks/cross_instrument/specviz_notebookGUI_interaction/specviz_notebook_gu...`
- `execute-all / process-notebooks (notebooks/cross_instrument/update_pure_parallel_wcs/NIRISS_correct_pure_parall...`
- `notebooks/MIRI/MIRI_IFU_YSOs_in_the_LMC/isha_nayak_ysos_in_the_lmc.ipynb`
- `notebooks/MIRI/MIRI_LRS_spectral_extraction/miri_lrs_advanced_extraction.ipynb`
- `notebooks/MIRI/MRS_Mstar_analysis/JWST_Mstar_dataAnalysis_analysis.ipynb`
- `notebooks/NIRCam/NIRCam_photometry/NIRCam_multiband_photometry.ipynb`
- `notebooks/NIRCam/NIRCam_wisp_subtraction/nircam_wisp_subtraction.ipynb`
- `notebooks/NIRCam/aperture_photometry/NIRCam_Aperture_Photometry_Example.ipynb`
- `notebooks/NIRCam/psf_photometry/NIRCam_PSF_Photometry_Example.ipynb`
- `notebooks/NIRCam/psf_photometry_basics/psf_photometry_basics.ipynb`
- `notebooks/NIRISS/NIRISS_WFSS_postpipeline/00_Optimal_extraction.ipynb`
- `notebooks/NIRISS/NIRISS_WFSS_postpipeline/02_Cross_correlation_template.ipynb`
- `notebooks/NIRSpec/NIRSpec_NSClean/BOTS_NSClean_example.ipynb`
- `notebooks/NIRSpec/NIRSpec_NSClean/IFU_NSClean_example.ipynb`
- `notebooks/NIRSpec/NIRSpec_NSClean/MOS_NSClean_example.ipynb`
- `notebooks/NIRSpec/cube_fitting/cube_fitting.ipynb`
- `notebooks/NIRSpec/galaxy_redshift/redshift_fitting.ipynb`
- `notebooks/NIRSpec/ifu_optimal/ifu_optimal.ipynb`
- `notebooks/NIRSpec/mos_master_background/Master_Background_MOS_Demo.ipynb`
- `notebooks/NIRSpec/mos_slits_to_sky/NIRSpec_MOS_slits_to_sky.ipynb`
- `notebooks/NIRSpec/mos_spectroscopy_advanced/MOSspec_advanced.ipynb`
- `notebooks/NIRSpec/msa_metafile/NIRSpec_MOS_MSA_metafile.ipynb`
- `notebooks/NIRSpec/optimal_extraction/Spectral_Extraction-static.ipynb`
- `notebooks/cross_instrument/asdf_example/asdf_example.ipynb`
- `notebooks/cross_instrument/composite_model_fitting/specfit_demo_3.ipynb`
- `notebooks/cross_instrument/photometry_extragalactic/imviz.ipynb`
- `notebooks/cross_instrument/stpsf_examples/stpsf_examples.ipynb`
- `notebooks/example_notebook/example_notebook.ipynb`
- `notebooks/jdaviz_demo/notebooks/Cubeviz.ipynb`
- `notebooks/jdaviz_demo/notebooks/Imviz.ipynb`
- `notebooks/jdaviz_demo/notebooks/Specviz_Specviz2d.ipynb`
- `notebooks/jdaviz_demo/notebooks/specreduce_extraction.ipynb`

</details>


## `spacetelescope/hst_notebooks`

| | Run | Date | Pass | Fail | Total |
|---|---|---|---|---|---|
| **Latest** | [#62](https://github.com/spacetelescope/hst_notebooks/actions/runs/52042822175) | 2026-12-27 | 50 | 26 | 77 |
| **Previous** | [#61](https://github.com/spacetelescope/hst_notebooks/actions/runs/50569008922) | 2026-12-20 | 68 | 9 | 77 |

- **New failures:** 17
- **Resolved failures:** 0
- **Consistent failures:** 9

### 🔴 New Failures (17)

- `execute-all / process-notebooks (notebooks/WFC3/ir_ima_visualization/IR_IMA_Visualization_with_an_Example_of_Ti...`
- `notebooks/ACS/acs_cte_forward_model/acs_cte_forward_model_example.ipynb`
- `notebooks/ACS/acs_saturation_trails/acs_saturation_trails.ipynb`
- `notebooks/ACS/acs_sbc_dark_analysis/acs_sbc_dark_analysis.ipynb`
- `notebooks/COS/DataDl/DataDl.ipynb`
- `notebooks/DrizzlePac/align_to_catalogs/align_to_catalogs.ipynb`
- `notebooks/DrizzlePac/drizzle_wfpc2/drizzle_wfpc2.ipynb`
- `notebooks/HASP/CoaddTutorial/CoaddTutorial.ipynb`
- `notebooks/HSLA/Intro/Intro.ipynb`
- `notebooks/STIS/cross-correlation/cross-correlation.ipynb`
- `notebooks/STIS/drizpac_notebook/STIS_DrizzlePac_Tutorial.ipynb`
- `notebooks/STIS/low_count_uncertainties/Low_Count_Uncertainties.ipynb`
- `notebooks/STIS/view_data/view_data.ipynb`
- `notebooks/WFC3/calwf3_recalibration/calwf3_recal_tvb.ipynb`
- `notebooks/WFC3/exception_report/wfc3_exception_report.ipynb`
- `notebooks/WFC3/image_displayer_analyzer/wfc3_image_displayer_analyzer.ipynb`
- `notebooks/WFC3/uvis_time_dependent_photometry/uvis_timedep_phot.ipynb`

### 🟢 Resolved Failures (0)

_No resolved failures_

### 🟡 Consistent Failures (9)

- `notebooks/ACS/acs_exception_report/exception_report_checks.ipynb`
- `notebooks/COS/LSF/LSF.ipynb`
- `notebooks/COS/SplitTag/SplitTag.ipynb`
- `notebooks/DrizzlePac/sky_matching/sky_matching.ipynb`
- `notebooks/HASP/FluxScaleTutorial/FluxScaleTutorial.ipynb`
- `notebooks/HASP/WavelengthAdjustment/WavelengthAdjustment.ipynb`
- `notebooks/WFC3/mast_api_psf/download_psf_cutouts.ipynb`
- `notebooks/WFC3/persistence/wfc3_ir_persistence.ipynb`
- `notebooks/WFC3/point_spread_function/hst_point_spread_function.ipynb`

### ✅ Consistent Successes (50)

<details>
<summary>Click to expand</summary>

- `execute-all / process-notebooks (notebooks/ACS/acs_grism_extraction_fullframe/slitlessutils_ACSWFC_fullframe_ex...`
- `execute-all / process-notebooks (notebooks/ACS/acs_grism_extraction_subarray/slitlessutils_ACSWFC_subarray_extr...`
- `execute-all / process-notebooks (notebooks/DrizzlePac/use_ds9_regions_in_tweakreg/use_ds9_regions_in_tweakreg.i...`
- `execute-all / process-notebooks (notebooks/DrizzlePac/using_updated_astrometry_solutions/using_updated_astromet...`
- `execute-all / process-notebooks (notebooks/STIS/contrast_sensitivity/STIS_Coronagraphic_Observation_Feasibility...`
- `execute-all / process-notebooks (notebooks/WFC3/ir_scattered_light_calwf3_corrections/Correcting_for_Scattered_...`
- `execute-all / process-notebooks (notebooks/WFC3/ir_scattered_light_manual_corrections/Correcting_for_Scattered_...`
- `execute-all / process-notebooks (notebooks/WFC3/slitlessutils_UVIS_fullframe_extraction/slitlessutils_UVIS_full...`
- `execute-all / process-notebooks (notebooks/WFC3/slitlessutils_UVIS_subarray_extraction/slitlessutils_UVIS_subar...`
- `execute-all / process-notebooks (notebooks/WFC3/uvis_pam_corrections/WFC3_UVIS_Pixel_Area_Map_Corrections_for_S...`
- `notebooks/ACS/acs_etc_cte/acs_etc_cte.ipynb`
- `notebooks/ACS/acs_findsat_mrt/acs_findsat_mrt_example.ipynb`
- `notebooks/ACS/acs_focus_diverse_epsfs/acs_focus_diverse_epsfs.ipynb`
- `notebooks/ACS/acs_pixel_area_maps/acs_pixel_area_maps.ipynb`
- `notebooks/ACS/acs_polarization_tools/acs_polarization_tools.ipynb`
- `notebooks/ACS/acs_reduction/acs_reduction.ipynb`
- `notebooks/ACS/acs_subarrays/acs_subarrays.ipynb`
- `notebooks/ACS/hst_orbits_ephem/hst_orbits_ephem.ipynb`
- `notebooks/COS/AsnFile/AsnFile.ipynb`
- `notebooks/COS/CalCOS/CalCOS.ipynb`
- `notebooks/COS/DayNight/DayNight.ipynb`
- `notebooks/COS/ExceptionReport/ExceptionReport.ipynb`
- `notebooks/COS/Extract/Extract.ipynb`
- `notebooks/COS/Setup/Setup.ipynb`
- `notebooks/COS/ViewData/ViewData.ipynb`
- `notebooks/DrizzlePac/align_mosaics/align_mosaics.ipynb`
- `notebooks/DrizzlePac/align_multiple_visits/align_multiple_visits.ipynb`
- `notebooks/DrizzlePac/align_sparse_fields/align_sparse_fields.ipynb`
- `notebooks/DrizzlePac/optimize_image_sampling/optimize_image_sampling.ipynb`
- `notebooks/HASP/DataDiagnostic/DataDiagnostics.ipynb`
- `notebooks/HASP/Setup/Setup.ipynb`
- `notebooks/HSLA/COSLifetimePositions/COSLifetimePositions.ipynb`
- `notebooks/HSLA/Setup/Setup.ipynb`
- `notebooks/NICMOS/nicmos_unit_conversion/nicmos_unit_conversion.ipynb`
- `notebooks/STIS/CoronagraphyViz/STIS_Coronagraphy_Visualization_v2.ipynb`
- `notebooks/STIS/calstis/calstis_2d_ccd.ipynb`
- `notebooks/STIS/custom_ccd_darks/custom_ccd_darks.ipynb`
- `notebooks/STIS/e1_notebook/wavecal-cross-corr.ipynb`
- `notebooks/STIS/extraction/1D_Extraction.ipynb`
- `notebooks/STIS/target_acquisition/target_acquisition.ipynb`
- `notebooks/STIS/time_tag/time_tag.ipynb`
- `notebooks/WFC3/calwf3_v1.0_cte/calwf3_with_v1.0_PCTE.ipynb`
- `notebooks/WFC3/filter_transformations/filter_transformations.ipynb`
- `notebooks/WFC3/flux_conversion_tool/flux_conversion_tool.ipynb`
- `notebooks/WFC3/photometry_examples/phot_examples.ipynb`
- `notebooks/WFC3/slitlessutils_IR_extraction/slitlessutils_IR_extraction.ipynb`
- `notebooks/WFC3/tvb_flattenramp/TVB_flattenramp_notebook.ipynb`
- `notebooks/WFC3/uvis_amp_equalization/uvis_amp_equalization.ipynb`
- `notebooks/WFC3/uvis_g280_transit/G280_Exoplanet_Transits.ipynb`
- `notebooks/WFC3/zeropoints/zeropoints.ipynb`

</details>

### ⚪ Other Status Changes (1)

- `notebooks/DrizzlePac/mask_satellite/mask_satellite.ipynb`: `success` → `cancelled`


## `spacetelescope/roman_notebooks`

| | Run | Date | Pass | Fail | Total |
|---|---|---|---|---|---|
| **Latest** | [#58](https://github.com/spacetelescope/roman_notebooks/actions/runs/52042704525) | 2026-12-27 | 35 | 3 | 38 |
| **Previous** | [#57](https://github.com/spacetelescope/roman_notebooks/actions/runs/50568899597) | 2026-12-20 | 37 | 0 | 38 |

- **New failures:** 3
- **Resolved failures:** 0
- **Consistent failures:** 0

### 🔴 New Failures (3)

- `notebooks/catalog_database_access/catalog_database_access.ipynb`
- `notebooks/crds_reference_files/readnoise_reffile.ipynb`
- `notebooks/stips/stips.ipynb`

### 🟢 Resolved Failures (0)

_No resolved failures_

### 🟡 Consistent Failures (0)

_No consistent failures_ ✅

### ✅ Consistent Successes (34)

<details>
<summary>Click to expand</summary>

- `notebooks/aperture_photometry/aperture_photometry.ipynb`
- `notebooks/background_visualization_tool/RBVT.ipynb`
- `notebooks/ccs_simulations/ccs_simulations.ipynb`
- `notebooks/crds_reference_files/area_reffile.ipynb`
- `notebooks/crds_reference_files/bad_pixels_mask_reffile.ipynb`
- `notebooks/crds_reference_files/crds_reference_files.ipynb`
- `notebooks/crds_reference_files/dark_reffile.ipynb`
- `notebooks/crds_reference_files/distortion_reffile.ipynb`
- `notebooks/crds_reference_files/flat_reffile.ipynb`
- `notebooks/crds_reference_files/gain_reffile.ipynb`
- `notebooks/crds_reference_files/linearity_reffile.ipynb`
- `notebooks/crds_reference_files/photom_reffile.ipynb`
- `notebooks/crds_reference_files/psf_reffile.ipynb`
- `notebooks/crds_reference_files/reference_pixel_reffile.ipynb`
- `notebooks/crds_reference_files/saturation_reffile.ipynb`
- `notebooks/data_discovery_and_access/data_discovery_and_access.ipynb`
- `notebooks/data_visualization/data_visualization.ipynb`
- `notebooks/data_visualization/jdaviz_data_visualization.ipynb`
- `notebooks/exposure_pipeline/exposure_pipeline.ipynb`
- `notebooks/footprint_visualization/footprint_visualization.ipynb`
- `notebooks/grism_spectral_extraction/grism_spectral_extraction.ipynb`
- `notebooks/ground_test_analysis/wfi_tvac_brightstar.ipynb`
- `notebooks/guiding_diagnostics_dashboard/guiding_diagnostics_dashboard.ipynb`
- `notebooks/measuring_galaxy_shapes/measuring_galaxy_shapes.ipynb`
- `notebooks/mosaic_pipeline/mosaic_pipeline.ipynb`
- `notebooks/pandeia/pandeia.ipynb`
- `notebooks/rist/rist.ipynb`
- `notebooks/roman_cutouts/roman_cutouts.ipynb`
- `notebooks/romanisim/romanisim.ipynb`
- `notebooks/stpsf/stpsf.ipynb`
- `notebooks/synphot/synphot.ipynb`
- `notebooks/time_domain_analysis/time_domain_analysis.ipynb`
- `notebooks/time_domain_simulations/time_domain_simulations.ipynb`
- `notebooks/working_with_asdf/working_with_asdf.ipynb`

</details>

### ⚪ Other Status Changes (1)

- `notebooks/target_visibility_tool/roman_target_visibility_tool.ipynb`: `cancelled` → `success`


## `spacetelescope/jwst-pipeline-notebooks`

| | Run | Date | Pass | Fail | Total |
|---|---|---|---|---|---|
| **Latest** | [#49](https://github.com/spacetelescope/jwst-pipeline-notebooks/actions/runs/52042922098) | 2026-12-27 | 7 | 10 | 18 |
| **Previous** | [#48](https://github.com/spacetelescope/jwst-pipeline-notebooks/actions/runs/50569044308) | 2026-12-20 | 18 | 0 | 18 |

- **New failures:** 10
- **Resolved failures:** 0
- **Consistent failures:** 0

### 🔴 New Failures (10)

- `notebooks/MIRI/Coronagraphy/JWPipeNB-MIRI-Coron.ipynb`
- `notebooks/MIRI/LRS-slitless-TSO/JWPipeNB-MIRI-LRS-slitless-TSO.ipynb`
- `notebooks/MIRI/MRS/JWPipeNB-MIRI-MRS.ipynb`
- `notebooks/NIRCAM/Coronagraphy/JWPipeNB-nircam-coronagraphy.ipynb`
- `notebooks/NIRCAM/Imaging/JWPipeNB-nircam-imaging.ipynb`
- `notebooks/NIRCAM/LW_Grism_Time_Series/JWPipeNB-NIRCam-LWGTS.ipynb`
- `notebooks/NIRISS/AMI/JWPipeNB-niriss-ami.ipynb`
- `notebooks/NIRISS/SOSS/JWPipeNB-niriss-soss.ipynb`
- `notebooks/NIRSPEC/FSlit/JWPipeNB-NIRSpec-FS.ipynb`
- `notebooks/NIRSPEC/IFU/JWPipeNB-NIRSpec-IFU.ipynb`

### 🟢 Resolved Failures (0)

_No resolved failures_

### 🟡 Consistent Failures (0)

_No consistent failures_ ✅

### ✅ Consistent Successes (7)

<details>
<summary>Click to expand</summary>

- `notebooks/MIRI/Imaging-TSO/JWPipeNB-MIRI-imaging-TSO.ipynb`
- `notebooks/MIRI/Imaging/JWPipeNB-MIRI-imaging.ipynb`
- `notebooks/MIRI/LRS-slit/JWPipeNB-MIRI-LRS-slit.ipynb`
- `notebooks/NIRCAM/WFSS/JWPipeNB-nircam-wfss.ipynb`
- `notebooks/NIRISS/Imaging/JWPipeNB-niriss-imaging.ipynb`
- `notebooks/NIRISS/WFSS/JWPipeNB-niriss-wfss.ipynb`
- `notebooks/NIRSPEC/BOTS/JWPipeNB-NIRSpec-BOTS.ipynb`

</details>

### ⚪ Other Status Changes (1)

- `notebooks/NIRSPEC/MOS/JWPipeNB-NIRSpec-MOS.ipynb`: `success` → `cancelled`

