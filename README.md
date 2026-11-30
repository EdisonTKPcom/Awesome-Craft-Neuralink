<div align="center">

# Awesome Craft Neuralink [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.

<img src="assets/craft-neuralink.svg" alt="Pixel-art evening lab with a generic electrode array on a bench, a monitor showing spike traces, and a small processing box, labelled CRAFT NEURALINK" width="100%">

![Tools](https://img.shields.io/badge/tools-26-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-6-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-11.5k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Neuralink?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Neuralink?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink/commits/main)

</div>

This list is narrower than Awesome Craft Neuro, which remains the general list for brain-computer interfaces, electrophysiology and neurotechnology. It focuses on open-source tooling used around intracortical and related implanted recordings: spike sorting, neural decoding, NWB and DANDI data tooling, BCI frameworks, and open recording hardware. Projects already listed in Awesome Craft Neuro appear here only as short pointers, except where this list adds a fuller or more specific entry. **Ethics and medical safety:** nothing in this list is a medical device, a treatment, or clinical advice. Invasive brain-computer interfaces and implant hardware are subject to medical-device regulation, institutional review and surgical oversight. Do not treat company announcements, press photos or blog posts as evidence of safety or efficacy. Neuralink device firmware is not open source. Published patient-count or milestone claims from companies are <span class="ev-goal">GOAL</span> or company statements unless they come from a peer-reviewed paper or a regulator. Descriptions come from each project's own README. Every GitHub entry below was checked on 2026-11-22.

## Contents

- [Dashboard](#dashboard)
- [Official Neuralink software](#official-neuralink-software)
- [Spike sorting and electrophysiology](#spike-sorting-and-electrophysiology)
- [Neural decoding](#neural-decoding)
- [Data standards and archives](#data-standards-and-archives)
- [BCI frameworks](#bci-frameworks)
- [Open recording hardware](#open-recording-hardware)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">26</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">6</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">11.5k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">4.4k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">11/26</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-22. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-22. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-22. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">11.5k</span>) and combined forks (<span class="ev-est">4.4k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (26 of 26 entries for stars, 26 of 26 for forks).
- Pushed in the last 30 days (<span class="ev-est">11/26</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-23. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>MNE-Python</b></td><td>BCI frameworks</td><td align="right"><span class="ev-fact">3.6k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>BrainFlow</b></td><td>BCI frameworks</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>CEBRA</b></td><td>Neural decoding</td><td align="right"><span class="ev-fact">1.1k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">4</td><td><b>OpenBCI GUI</b></td><td>Open recording hardware</td><td align="right"><span class="ev-fact">986</span></td><td><code>█████</code></td></tr>
<tr><td align="center">5</td><td><b>SpikeInterface</b></td><td>Spike sorting and electrophysiology</td><td align="right"><span class="ev-fact">872</span></td><td><code>█████</code></td></tr>
<tr><td align="center">6</td><td><b>Kilosort</b></td><td>Spike sorting and electrophysiology</td><td align="right"><span class="ev-fact">640</span></td><td><code>████</code></td></tr>
<tr><td align="center">7</td><td><b>tsui</b></td><td>Official Neuralink software</td><td align="right"><span class="ev-fact">533</span></td><td><code>███</code></td></tr>
<tr><td align="center">8</td><td><b>phy</b></td><td>Spike sorting and electrophysiology</td><td align="right"><span class="ev-fact">437</span></td><td><code>██</code></td></tr>
<tr><td align="center">9</td><td><b>Open Ephys GUI</b></td><td>Spike sorting and electrophysiology</td><td align="right"><span class="ev-fact">251</span></td><td><code>█</code></td></tr>
<tr><td align="center">10</td><td><b>PyNWB</b></td><td>Data standards and archives</td><td align="right"><span class="ev-fact">226</span></td><td><code>█</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Official Neuralink software" : 766
    "Spike sorting and electrophysiology" : 2379
    "Neural decoding" : 1426
    "Data standards and archives" : 362
    "BCI frameworks" : 5603
    "Open recording hardware" : 1003
```

### Licences

![MIT](https://img.shields.io/badge/MIT-10-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-5-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-4-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-3-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-2-64748b?style=flat-square) ![Unlicense](https://img.shields.io/badge/Unlicense-1-64748b?style=flat-square) ![CC-BY-SA-4.0](https://img.shields.io/badge/CC--BY--SA--4.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with neural recordings or hardware. Mixed-licence repositories, non-OSI licences, missing licence files and stale projects are flagged in the entry text. Nothing here is a medical device or clinical advice.

## Official Neuralink software

The verified Neuralink organisation on GitHub is neuralinkcorp. In this snapshot it had three public repositories: datarepo, plus forks of Electron and joypad-os that are not implant or BCI software and are not listed. The older neuralink organisation still publishes tsui and DicomPreview, which are also not implant software; they are listed below so the public org is complete. Forks of CertStream and DAPLink on that organisation were omitted. A public Neuralink compression-challenge repository was not found on either organisation. Neuralink device firmware is not open source.

- [datarepo](https://github.com/neuralinkcorp/datarepo) - A simple query interface for multimodal data at any scale, with a declarative Python catalog, connectors for Delta Lake and Parquet, static catalog sites and a generated read-only API. This is the public software from the verified Neuralink GitHub organisation in this snapshot. GitHub could not match a standard SPDX licence; the licence file is Apache-2.0. Neuralink device firmware is not in this repository and is not open source. ![Stars](https://img.shields.io/github/stars/neuralinkcorp/datarepo?style=flat-square&label=%E2%AD%90)
- [DicomPreview](https://github.com/neuralink/DicomPreview) - A macOS Quick Look extension for previewing DICOM files in Finder, intended for engineering and R&D introspection rather than clinical use. This is not implant or BCI software. ![Stars](https://img.shields.io/github/stars/neuralink/DicomPreview?style=flat-square&label=%E2%AD%90)
- [tsui](https://github.com/neuralink/tsui) - An experimental elegant TUI for configuring Tailscale on macOS and Linux. This is not implant or BCI software. ![Stars](https://img.shields.io/github/stars/neuralink/tsui?style=flat-square&label=%E2%AD%90)

## Spike sorting and electrophysiology

These spike-sorting and recording tools are also listed in Awesome Craft Neuro, so the entries here are short pointers. This list keeps them because they are the usual open-source path from intracortical recordings to sorted spikes.

- [Kilosort](https://github.com/MouseLand/Kilosort) - Fast spike-sorting algorithm with drift correction, developed by MouseLand. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/MouseLand/Kilosort?style=flat-square&label=%E2%AD%90)
- [MountainSort 5](https://github.com/flatironinstitute/mountainsort5) - The most recent version of the MountainSort spike-sorting algorithm, using Isosplit clustering and SpikeInterface for I/O and preprocessing. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/flatironinstitute/mountainsort5?style=flat-square&label=%E2%AD%90)
- [Open Ephys GUI](https://github.com/open-ephys/plugin-GUI) - Software for processing, recording and visualising multichannel electrophysiology data. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/open-ephys/plugin-GUI?style=flat-square&label=%E2%AD%90)
- [phy](https://github.com/cortex-lab/phy) - Interactive visualisation and manual spike-sorting tool for large-scale ephys data. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/cortex-lab/phy?style=flat-square&label=%E2%AD%90)
- [SpikeGLX](https://github.com/billkarsh/SpikeGLX) - Recording-system GUI widely used with Neuropixels and National Instruments hardware. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence; the licence file is a 3-clause BSD-style HHMI / Janelia Research Campus licence. ![Stars](https://img.shields.io/github/stars/billkarsh/SpikeGLX?style=flat-square&label=%E2%AD%90)
- [SpikeInterface](https://github.com/SpikeInterface/spikeinterface) - Python framework for building flexible spike-sorting pipelines, with wrappers for many sorters. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/SpikeInterface/spikeinterface?style=flat-square&label=%E2%AD%90)

## Neural decoding

BRAND, FALCON, Neural Data Transformers, NDT3 and POYO were not full entries in Awesome Craft Neuro when that list was published. NLB tools and CEBRA remain short pointers to that list.

- [BRAND](https://github.com/brandbci/brand) - Backend for Real-time Asynchronous Neural Decoding, a graph of separate processes that communicate through Redis, with experiment graphs defined in YAML. ![Stars](https://img.shields.io/github/stars/brandbci/brand?style=flat-square&label=%E2%AD%90)
- [CEBRA](https://github.com/AdaptiveMotorControlLab/CEBRA) - Learnable latent embeddings for jointly analysing behavioural and neural data. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence; versions from 0.4.0 use Apache-2.0, while earlier versions used a non-commercial licence. ![Stars](https://img.shields.io/github/stars/AdaptiveMotorControlLab/CEBRA?style=flat-square&label=%E2%AD%90)
- [FALCON Benchmark](https://github.com/snel-repo/falcon-challenge) - Core code for submitting decoders to the FALCON few-shot intracortical BCI challenge, with human, monkey and songbird datasets hosted on DANDI. Last push 2025-11-14. Stale: last push 2025-11-14, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/snel-repo/falcon-challenge?style=flat-square&label=%E2%AD%90)
- [Neural Data Transformer 3](https://github.com/joel99/ndt3) - Repository for training and running inference on NDT3 models, including pretrained models. The README calls it a foundation model for motor BCI. ![Stars](https://img.shields.io/github/stars/joel99/ndt3?style=flat-square&label=%E2%AD%90)
- [Neural Data Transformers](https://github.com/snel-repo/neural-data-transformers) - Reference code for the Neural Data Transformers paper on representation learning for neural population activity, including Neural Latents Benchmark configuration files. The README says the code is provided as reference. The last push in this snapshot was 2022-02-25. Stale: last push 2022-02-25, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/snel-repo/neural-data-transformers?style=flat-square&label=%E2%AD%90)
- [NLB tools](https://github.com/neurallatents/nlb_tools) - Python tools for the Neural Latents Benchmark, a challenge on inferring latent dynamics from neural population recordings. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/neurallatents/nlb_tools?style=flat-square&label=%E2%AD%90)
- [POYO](https://github.com/nerdslab/poyo) - Official codebase for POYO, a neural population decoding framework published at NeurIPS 2023. ![Stars](https://img.shields.io/github/stars/nerdslab/poyo?style=flat-square&label=%E2%AD%90)

## Data standards and archives

DANDI CLI and PyNWB are listed in full in Awesome Craft Neuro. NeuroConv and NWB GUIDE are additional conversion tools for getting recordings into NWB.

- [DANDI CLI](https://github.com/dandi/dandi-cli) - Command-line client for the DANDI archive of cellular neurophysiology data stored with NWB. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/dandi/dandi-cli?style=flat-square&label=%E2%AD%90)
- [NeuroConv](https://github.com/CatalystNeuro/neuroconv) - Python tools that automatically convert neurophysiology data to NWB, including converters for many proprietary acquisition formats. ![Stars](https://img.shields.io/github/stars/CatalystNeuro/neuroconv?style=flat-square&label=%E2%AD%90)
- [NWB GUIDE](https://github.com/NeurodataWithoutBorders/nwb-guide) - Desktop app that provides a no-code graphical interface for converting neurophysiology data to NWB. ![Stars](https://img.shields.io/github/stars/NeurodataWithoutBorders/nwb-guide?style=flat-square&label=%E2%AD%90)
- [PyNWB](https://github.com/NeurodataWithoutBorders/pynwb) - Python API for reading and writing data in the Neurodata Without Borders (NWB) format. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence, and no licence file was found at the repository root in this snapshot. ![Stars](https://img.shields.io/github/stars/NeurodataWithoutBorders/pynwb?style=flat-square&label=%E2%AD%90)

## BCI frameworks

Official BCI2000 and OpenViBE distributions were still not found as maintained public GitHub repositories in this snapshot, so they are not listed. BrainFlow, MNE-Python and Timeflux are short pointers to Awesome Craft Neuro.

- [BrainFlow](https://github.com/brainflow-dev/brainflow) - Library to acquire, parse and analyse EEG, EMG, ECG and other biosignals from many boards. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence; the licence file is MIT. ![Stars](https://img.shields.io/github/stars/brainflow-dev/brainflow?style=flat-square&label=%E2%AD%90)
- [MNE-Python](https://github.com/mne-tools/mne-python) - Python package for acquiring, preprocessing, analysing and visualising MEG, EEG and other electrophysiological data. Also listed in Awesome Craft Neuro. ![Stars](https://img.shields.io/github/stars/mne-tools/mne-python?style=flat-square&label=%E2%AD%90)
- [Timeflux](https://github.com/timeflux/timeflux) - Python framework for real-time biosignal processing and BCI applications. Also listed in Awesome Craft Neuro. The last push in this snapshot was 2024-09-23. Stale: last push 2024-12-04, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/timeflux/timeflux?style=flat-square&label=%E2%AD%90)

## Open recording hardware

OpenBCI GUI is also listed in Awesome Craft Neuro. Open Ephys Onix software and the Open Neuro Interface specification are listed here because they sit closer to implanted and headstage recording hardware.

- [Bonsai Onix1](https://github.com/open-ephys/bonsai-onix1) - Bonsai library for the Open Ephys Onix acquisition system. ![Stars](https://img.shields.io/github/stars/open-ephys/bonsai-onix1?style=flat-square&label=%E2%AD%90)
- [Open Neuro Interface](https://github.com/open-ephys/ONI) - Hardware specification and API documentation for the Open Neuro Interface. It uses CC-BY-SA-4.0, a content licence rather than a typical OSI software licence. ![Stars](https://img.shields.io/github/stars/open-ephys/ONI?style=flat-square&label=%E2%AD%90)
- [OpenBCI GUI](https://github.com/OpenBCI/OpenBCI_GUI) - Cross-platform application for acquiring and visualising data from OpenBCI Cyton and Ganglion boards. Also listed in Awesome Craft Neuro. The last push in this snapshot was 2025-03-31. ![Stars](https://img.shields.io/github/stars/OpenBCI/OpenBCI_GUI?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin tools, including full nodes, wallets, libraries, and related infrastructure.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software. This list does not claim that unidentified sightings are extraterrestrial.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Neuralink&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Neuralink&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
