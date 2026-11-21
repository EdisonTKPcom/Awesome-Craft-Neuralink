#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-22"
ACTIVE_SINCE = "2026-10-23"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft AWS', 'Awesome-Craft-AWS', 'A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.'),
    ('Awesome Craft Azure', 'Awesome-Craft-Azure', 'A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.'),
    ('Awesome Craft Bitcoin', 'Awesome-Craft-Bitcoin', 'A curated list of open-source Bitcoin tools, including full nodes, wallets, libraries, and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft ClickUp', 'Awesome-Craft-ClickUp', 'A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft GCP', 'Awesome-Craft-GCP', 'A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft GTA6', 'Awesome-Craft-GTA6', 'A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft HomeRobot', 'Awesome-Craft-HomeRobot', 'A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft Hyperloop', 'Awesome-Craft-Hyperloop', 'A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Microsoft365', 'Awesome-Craft-Microsoft365', 'A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.'),
    ('Awesome Craft Monday', 'Awesome-Craft-Monday', 'A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.'),
    ('Awesome Craft Neuralink', 'Awesome-Craft-Neuralink', 'A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware. Neuralink device firmware is not open source.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Notion', 'Awesome-Craft-Notion', 'A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.'),
    ('Awesome Craft PersonalFinance', 'Awesome-Craft-PersonalFinance', 'A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.'),
    ('Awesome Craft QuantumComputing', 'Awesome-Craft-QuantumComputing', 'A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft UFO', 'Awesome-Craft-UFO', 'A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software. This list does not claim that unidentified sightings are extraterrestrial.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

RELATED = [e for e in RELATED_ALL if e[1] != 'Awesome-Craft-Neuralink']

TITLE = 'Awesome Craft Neuralink'
SLUG = 'Awesome-Craft-Neuralink'
TAGLINE = 'A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.'
SVG = 'craft-neuralink.svg'
SVG_ALT = 'Pixel-art evening lab with a generic electrode array on a bench, a monitor showing spike traces, and a small processing box, labelled CRAFT NEURALINK'
LEAD = (
    "This list is narrower than Awesome Craft Neuro, which remains the general list for brain-computer interfaces, electrophysiology and neurotechnology. "
    "It focuses on open-source tooling used around intracortical and related implanted recordings: spike sorting, neural decoding, NWB and DANDI data tooling, BCI frameworks, and open recording hardware. "
    "Projects already listed in Awesome Craft Neuro appear here only as short pointers, except where this list adds a fuller or more specific entry. "
    "**Ethics and medical safety:** nothing in this list is a medical device, a treatment, or clinical advice. Invasive brain-computer interfaces and implant hardware are subject to medical-device regulation, institutional review and surgical oversight. "
    "Do not treat company announcements, press photos or blog posts as evidence of safety or efficacy. Neuralink device firmware is not open source. "
    "Published patient-count or milestone claims from companies are <span class=\"ev-goal\">GOAL</span> or company statements unless they come from a peer-reviewed paper or a regulator. "
    "Descriptions come from each project's own README. Every GitHub entry below was checked on 2026-11-22."
)
LICENCE_NOTE = 'Read each project licence before you use it with neural recordings or hardware. Mixed-licence repositories, non-OSI licences, missing licence files and stale projects are flagged in the entry text. Nothing here is a medical device or clinical advice.'

C = [('Official Neuralink software', None, [('datarepo', 'neuralinkcorp/datarepo', 'A simple query interface for multimodal data at any scale, with a declarative Python catalog, connectors for Delta Lake and Parquet, static catalog sites and a generated read-only API. This is the public software from the verified Neuralink GitHub organisation in this snapshot. GitHub could not match a standard SPDX licence; the licence file is Apache-2.0. Neuralink device firmware is not in this repository and is not open source'), ('DicomPreview', 'neuralink/DicomPreview', 'A macOS Quick Look extension for previewing DICOM files in Finder, intended for engineering and R&D introspection rather than clinical use. This is not implant or BCI software'), ('tsui', 'neuralink/tsui', 'An experimental elegant TUI for configuring Tailscale on macOS and Linux. This is not implant or BCI software')]), ('Spike sorting and electrophysiology', None, [('Kilosort', 'MouseLand/Kilosort', 'Fast spike-sorting algorithm with drift correction, developed by MouseLand. Also listed in Awesome Craft Neuro'), ('MountainSort 5', 'flatironinstitute/mountainsort5', 'The most recent version of the MountainSort spike-sorting algorithm, using Isosplit clustering and SpikeInterface for I/O and preprocessing. Also listed in Awesome Craft Neuro'), ('Open Ephys GUI', 'open-ephys/plugin-GUI', 'Software for processing, recording and visualising multichannel electrophysiology data. Also listed in Awesome Craft Neuro'), ('phy', 'cortex-lab/phy', 'Interactive visualisation and manual spike-sorting tool for large-scale ephys data. Also listed in Awesome Craft Neuro'), ('SpikeGLX', 'billkarsh/SpikeGLX', 'Recording-system GUI widely used with Neuropixels and National Instruments hardware. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence; the licence file is a 3-clause BSD-style HHMI / Janelia Research Campus licence'), ('SpikeInterface', 'SpikeInterface/spikeinterface', 'Python framework for building flexible spike-sorting pipelines, with wrappers for many sorters. Also listed in Awesome Craft Neuro')]), ('Neural decoding', None, [('BRAND', 'brandbci/brand', 'Backend for Real-time Asynchronous Neural Decoding, a graph of separate processes that communicate through Redis, with experiment graphs defined in YAML'), ('CEBRA', 'AdaptiveMotorControlLab/CEBRA', 'Learnable latent embeddings for jointly analysing behavioural and neural data. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence; versions from 0.4.0 use Apache-2.0, while earlier versions used a non-commercial licence'), ('FALCON Benchmark', 'snel-repo/falcon-challenge', 'Core code for submitting decoders to the FALCON few-shot intracortical BCI challenge, with human, monkey and songbird datasets hosted on DANDI. Last push 2025-11-14'), ('Neural Data Transformer 3', 'joel99/ndt3', 'Repository for training and running inference on NDT3 models, including pretrained models. The README calls it a foundation model for motor BCI'), ('Neural Data Transformers', 'snel-repo/neural-data-transformers', 'Reference code for the Neural Data Transformers paper on representation learning for neural population activity, including Neural Latents Benchmark configuration files. The README says the code is provided as reference. The last push in this snapshot was 2022-02-25'), ('NLB tools', 'neurallatents/nlb_tools', 'Python tools for the Neural Latents Benchmark, a challenge on inferring latent dynamics from neural population recordings. Also listed in Awesome Craft Neuro'), ('POYO', 'nerdslab/poyo', 'Official codebase for POYO, a neural population decoding framework published at NeurIPS 2023')]), ('Data standards and archives', None, [('DANDI CLI', 'dandi/dandi-cli', 'Command-line client for the DANDI archive of cellular neurophysiology data stored with NWB. Also listed in Awesome Craft Neuro'), ('NeuroConv', 'CatalystNeuro/neuroconv', 'Python tools that automatically convert neurophysiology data to NWB, including converters for many proprietary acquisition formats'), ('NWB GUIDE', 'NeurodataWithoutBorders/nwb-guide', 'Desktop app that provides a no-code graphical interface for converting neurophysiology data to NWB'), ('PyNWB', 'NeurodataWithoutBorders/pynwb', 'Python API for reading and writing data in the Neurodata Without Borders (NWB) format. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence, and no licence file was found at the repository root in this snapshot')]), ('BCI frameworks', None, [('BrainFlow', 'brainflow-dev/brainflow', 'Library to acquire, parse and analyse EEG, EMG, ECG and other biosignals from many boards. Also listed in Awesome Craft Neuro. GitHub could not match a standard SPDX licence; the licence file is MIT'), ('MNE-Python', 'mne-tools/mne-python', 'Python package for acquiring, preprocessing, analysing and visualising MEG, EEG and other electrophysiological data. Also listed in Awesome Craft Neuro'), ('Timeflux', 'timeflux/timeflux', 'Python framework for real-time biosignal processing and BCI applications. Also listed in Awesome Craft Neuro. The last push in this snapshot was 2024-09-23')]), ('Open recording hardware', None, [('Bonsai Onix1', 'open-ephys/bonsai-onix1', 'Bonsai library for the Open Ephys Onix acquisition system'), ('Open Neuro Interface', 'open-ephys/ONI', 'Hardware specification and API documentation for the Open Neuro Interface. It uses CC-BY-SA-4.0, a content licence rather than a typical OSI software licence'), ('OpenBCI GUI', 'OpenBCI/OpenBCI_GUI', 'Cross-platform application for acquiring and visualising data from OpenBCI Cyton and Ganglion boards. Also listed in Awesome Craft Neuro. The last push in this snapshot was 2025-03-31')])]

CATS = ['Official Neuralink software', 'Spike sorting and electrophysiology', 'Neural decoding', 'Data standards and archives', 'BCI frameworks', 'Open recording hardware']

INTRO = {'Official Neuralink software': 'The verified Neuralink organisation on GitHub is neuralinkcorp. In this snapshot it had three public repositories: datarepo, plus forks of Electron and joypad-os that are not implant or BCI software and are not listed. The older neuralink organisation still publishes tsui and DicomPreview, which are also not implant software; they are listed below so the public org is complete. Forks of CertStream and DAPLink on that organisation were omitted. A public Neuralink compression-challenge repository was not found on either organisation. Neuralink device firmware is not open source.', 'Spike sorting and electrophysiology': 'These spike-sorting and recording tools are also listed in Awesome Craft Neuro, so the entries here are short pointers. This list keeps them because they are the usual open-source path from intracortical recordings to sorted spikes.', 'Neural decoding': 'BRAND, FALCON, Neural Data Transformers, NDT3 and POYO were not full entries in Awesome Craft Neuro when that list was published. NLB tools and CEBRA remain short pointers to that list.', 'Data standards and archives': 'DANDI CLI and PyNWB are listed in full in Awesome Craft Neuro. NeuroConv and NWB GUIDE are additional conversion tools for getting recordings into NWB.', 'BCI frameworks': 'Official BCI2000 and OpenViBE distributions were still not found as maintained public GitHub repositories in this snapshot, so they are not listed. BrainFlow, MNE-Python and Timeflux are short pointers to Awesome Craft Neuro.', 'Open recording hardware': 'OpenBCI GUI is also listed in Awesome Craft Neuro. Open Ephys Onix software and the Open Neuro Interface specification are listed here because they sit closer to implanted and headstage recording hardware.'}

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n] + "\n")
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
