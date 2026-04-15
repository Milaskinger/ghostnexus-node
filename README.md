# ghostnexus-node — Provider Node

[![PyPI version](https://img.shields.io/pypi/v/ghostnexus-node.svg)](https://pypi.org/project/ghostnexus-node/)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

**Share your GPU on the GhostNexus decentralized cloud and earn passive income.**

```bash
pip install ghostnexus-node
export GHOSTNEXUS_PROVIDER_API_KEY="gn_live_YOUR_KEY"
ghostnexus-node
```

> RTX 4090 earns ~$0.35/hr at $0.50/hr pricing (70% payout). 24/7 passive income from idle GPU time.

---

## 💰 Earnings Estimate

| GPU         | GhostNexus rate | Your cut (70%) | Monthly (24/7) |
|-------------|----------------|----------------|----------------|
| RTX 4090    | $0.50/hr       | **$0.35/hr**   | **~$252**      |
| RTX 4080    | $0.40/hr       | $0.28/hr       | ~$202          |
| RTX 3090    | $0.30/hr       | $0.21/hr       | ~$151          |
| A100 40GB   | $1.50/hr       | $1.05/hr       | ~$756          |

Earnings depend on utilization. Sign up at [ghostnexus.net/start](https://ghostnexus.net/start).

---

## 🚀 Quick Start

### 1. Install

```bash
pip install ghostnexus-node
```

### 2. Get your provider API key

Sign up at [ghostnexus.net](https://ghostnexus.net) and go to **Dashboard → Provider → Get API Key**.

### 3. Run

```bash
export GHOSTNEXUS_PROVIDER_API_KEY="gn_live_YOUR_KEY"
ghostnexus-node
```

---

## ⚙️ Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `GHOSTNEXUS_PROVIDER_API_KEY` | *(required)* | Your provider API key |
| `GHOSTNEXUS_WS_URL` | `wss://ghostnexus.net/ws/provider` | WebSocket endpoint |
| `GHOSTNEXUS_DOCKER_IMAGE` | `python:3.11-slim` | Docker image for job sandboxing |
| `GHOSTNEXUS_JOB_MEMORY` | `512m` | Memory limit per job |
| `GHOSTNEXUS_JOB_CPUS` | `1.0` | CPU limit per job |
| `GHOSTNEXUS_GPU_PASSTHROUGH` | `false` | Pass GPU into containers |
| `GHOSTNEXUS_JOB_TIMEOUT` | `300` | Max job duration (seconds) |
| `LOG_LEVEL` | `INFO` | Logging verbosity |

### Recommended for RTX GPU providers

```bash
export GHOSTNEXUS_GPU_PASSTHROUGH=true
export GHOSTNEXUS_JOB_MEMORY=8g
export GHOSTNEXUS_JOB_CPUS=4.0
export GHOSTNEXUS_JOB_TIMEOUT=3600
```

---

## 🛡️ Security

Jobs run in Docker containers with strict sandboxing:

- `--network=none` — no internet access
- `--read-only` — immutable filesystem
- `--cap-drop=ALL` — no Linux capabilities
- `--security-opt no-new-privileges:true` — no privilege escalation
- `--user 65534` — runs as `nobody`
- Hard memory + CPU limits via cgroups

**Prerequisites:** Python 3.9+, Docker, NVIDIA GPU + drivers, NVIDIA Container Toolkit (for GPU passthrough)

---

## 🐧 Linux systemd service

```ini
[Unit]
Description=GhostNexus Provider Node
After=network.target docker.service

[Service]
Type=simple
Environment=GHOSTNEXUS_PROVIDER_API_KEY=gn_live_YOUR_KEY
Environment=GHOSTNEXUS_GPU_PASSTHROUGH=true
Environment=GHOSTNEXUS_JOB_MEMORY=8g
Environment=GHOSTNEXUS_JOB_CPUS=4.0
ExecStart=/usr/local/bin/ghostnexus-node
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable ghostnexus-node && sudo systemctl start ghostnexus-node
```

---

## 🪟 Windows auto-start

Create `start_provider.bat`:

```bat
@echo off
set GHOSTNEXUS_PROVIDER_API_KEY=gn_live_YOUR_KEY
set GHOSTNEXUS_GPU_PASSTHROUGH=true
set GHOSTNEXUS_JOB_MEMORY=8g
pythonw -m ghostnexus_node
```

Add to `shell:startup` for auto-run on boot.

---

## 🤝 Contributing

```bash
git clone https://github.com/Milaskinger/ghostnexus-node
cd ghostnexus-node
pip install -e ".[dev]"
```

---

## 🔗 Links

- [ghostnexus.net/start](https://ghostnexus.net/start) — Become a provider
- [PyPI](https://pypi.org/project/ghostnexus-node/) — Package
- [ghostnexus-python](https://github.com/Milaskinger/ghostnexus-python) — Client SDK
- [contact@ghostnexus.net](mailto:contact@ghostnexus.net) — Support

---

## 📄 License

MIT — see [LICENSE](LICENSE).
