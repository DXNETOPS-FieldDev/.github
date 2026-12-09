<p align="center">
  <img src="images/broadcom-logo.png" alt="Broadcom" width="80" />
</p>

<h1 align="center">DX NetOps Field Development</h1>

<p align="center">
  Enhancements and customizations for <strong>DX NetOps</strong>, built by the Broadcom field team —
  <br />
  dashboard packs, Performance Center App Views, and integrations &amp; connectors.
</p>

<p align="center">
  <a href="#projects">Projects</a> ·
  <a href="#using-these-projects">Using these projects</a>
</p>

---

## Projects

**Everything here is public — browse it, clone it, and run it in your own environment.**
Each repository carries its own installation and configuration guide.

### Dashboard packs

Importable Grafana dashboards you install against a NetOps data source.

| Project | What it does |
|---|---|
| **[dashboard‑flow‑pack](https://github.com/DXNETOPS-FieldDev/dashboard-flow-pack)** | NetFlow/IPFIX traffic analysis dashboards for DX NetOps Performance Center flow data, queried live through its OData4 API via the Infinity datasource. |
| **[dashboard‑flow1‑pack](https://github.com/DXNETOPS-FieldDev/dashboard-flow1-pack)** | First-generation flow and conversation dashboards (superseded by [dashboard-flow-pack](https://github.com/DXNETOPS-FieldDev/dashboard-flow-pack)) for DX NetOps Performance Center, queried live through PC's OData4 API with no ingestion or caching layer in between. |
| **[dashboard‑flow2‑pack](https://github.com/DXNETOPS-FieldDev/dashboard-flow2-pack)** | NetFlow/IPFIX conversation and protocol dashboards for Performance Center flow data (OData4) — overview, conversations, conversation detail, group conversations, and top protocols by interface group. |
| **[dashboard‑ncm‑pack](https://github.com/DXNETOPS-FieldDev/dashboard-ncm-pack)** | Network Configuration Management dashboards for DX NetOps NCM — compliance, devices, events, jobs, policies, standards and tests — queried live from the NCM REST API. |
| **[dashboard‑spectrum‑pack](https://github.com/DXNETOPS-FieldDev/dashboard-spectrum-pack)** | The CABI Operational Reports for DX NetOps Spectrum, rebuilt as Grafana dashboards — alarm log, alarm activity by user, alarm count trend and more, with a per-report import guide and a catalog of screenshots. |
| **[dashboard‑wan‑performance‑pack](https://github.com/DXNETOPS-FieldDev/dashboard-wan-performance-pack)** | WAN performance dashboards for DX NetOps — is a site down or slow, which sites lose packets and what is on those links, top device bandwidth, and an SD-WAN router deep dive. Queried live from Performance Center OData4 (Site Health also reads AppNeta). |
| **[grafana‑operational‑reports](https://github.com/DXNETOPS-FieldDev/grafana-operational-reports)** | The CABI Operational Reports for DX NetOps Spectrum, rebuilt as Grafana dashboards — alarm log, alarm activity by user, alarm count trend and more, with a per-report import guide and a catalog of screenshots. |

### App Views (Performance Center)

Interactive apps that run inside the NetOps Performance Center portal and use its own
services — no separate backend to stand up.

| Project | What it does |
|---|---|
| **[Device‑Geo‑Editor](https://github.com/DXNETOPS-FieldDev/Device-Geo-Editor)** | View and edit the geographic coordinates of managed devices from inside the Portal — address geocoding, a draggable map pin, and a one-click write back to the DA REST API. |
| **[ThresholdReport](https://github.com/DXNETOPS-FieldDev/ThresholdReport)** | A searchable view of every DX NetOps Performance Management threshold profile, its event rules, and the devices each rule applies to — including rules whose devices have no polled items, which the standard DA UI does not surface. CSV export. |
| **[WeatherMap](https://github.com/DXNETOPS-FieldDev/WeatherMap)** | Puts the network on a map — devices, SD-WAN tunnels, AppNeta paths, Spectrum alarms, weather and power-grid events in one geographic view, so an operator can see *where* something is going wrong at a glance. |

### Integrations & connectors

Software that moves data or alarms between NetOps products and other platforms.

| Project | What it does |
|---|---|
| **[appneta‑ia‑bridge](https://github.com/DXNETOPS-FieldDev/appneta-ia-bridge)** | Bridges AppNeta Intelligent Alarms into Spectrum/Smarts as SNMP traps. |
| **[generate‑connector‑cli](https://github.com/DXNETOPS-FieldDev/generate-connector-cli)** | Generates AppNeta alarm connector JSON from a TOML configuration file. |
| **[generate‑connector‑gui](https://github.com/DXNETOPS-FieldDev/generate-connector-gui)** | A browser-based generator for AppNeta alarm connectors, packaged as a Docker container. |

---

## Using these projects

**Start with the repository's own README.** Each one documents its prerequisites, how to
install it, and how to configure it against your environment — App Views ship as a
deployable zip, the Grafana repositories ship importable dashboard JSON plus a deployment
script.

**Check the `LICENSE` file before you reuse anything.** This page does not itself grant
any usage rights, and the terms differ between repositories. If a repository you need is
missing a license, open an issue on it and we will clarify the terms.

**Questions, bugs, or a request?** Open an issue on the relevant repository — that is the
fastest way to reach the people who built it.

**Part of the team?** Sign in to GitHub as an organization member — this page has a
member view with project status, roadmap, and onboarding.

---

<p align="center">
  <sub>Built by the DX NetOps field team at Broadcom.</sub>
</p>
