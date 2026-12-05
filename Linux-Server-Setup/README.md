# Project 02: Linux Server Setup & Process Guide

This project uses a Linux environment (Ubuntu in WSL, a Linux VM, or GitHub Codespaces) to prepare and run the Flask service created in **Project 01**.

## Repository layout

```text
Kaviya-Shree/
├── Cloud-Architecture-Deployment/
│   ├── app.py
│   └── requirements.txt
└── Linux-Server-Setup/
    ├── README.md
    └── scripts/
        └── setup.sh
```

## 1. Open a Linux terminal and inspect the environment

Run these commands from the repository root:

```bash
uname -a
df -h
free -h
```

- `uname -a` — displays Linux kernel and system information.
- `df -h` — shows filesystem disk usage in readable units.
- `free -h` — shows memory and swap usage.

## 2. Run the setup script

The script installs Python dependencies in a project-local virtual environment, creates a log directory, starts Project 01 with Gunicorn in the background, stores its process ID, and checks the health endpoint.

```bash
chmod +x Linux-Server-Setup/scripts/setup.sh
./Linux-Server-Setup/scripts/setup.sh
```

Run it from the repository root so it can find `Cloud-Architecture-Deployment/`. On Ubuntu, the script can install missing system packages with apt when it has root or sudo access. In managed Codespaces environments, Python 3 is usually already available.

The app listens on `127.0.0.1:5000` by default. To choose another port:

```bash
PORT=5050 ./Linux-Server-Setup/scripts/setup.sh
```

## 3. Verify the service, process, port, and logs

```bash
curl http://127.0.0.1:5000/health
ss -tulpn | grep ':5000'
ps -ef | grep '[g]unicorn'
tail -n 30 Linux-Server-Setup/logs/app.log
```

Expected health response from Project 01:

```json
{"status":"ok"}
```

The exact JSON formatting may differ. If you used a custom port, replace `5000` in the commands.

To stop the process started by this script:

```bash
kill "$(cat Linux-Server-Setup/logs/app.pid)"
rm -f Linux-Server-Setup/logs/app.pid
```

## 4. Linux DevOps cheatsheet — 10 commands

| Command | What it does |
|---|---|
| `pwd` | Prints the current working directory. |
| `ls -la` | Lists files, including hidden files, with details. |
| `grep` | Searches text for a matching word or pattern. |
| `tail -f file.log` | Follows a log file as new lines are added. Press Ctrl+C to stop. |
| `chmod +x script.sh` | Adds execute permission to a script. |
| `ps aux` | Lists running processes. |
| `ss -tulpn` | Shows listening TCP/UDP sockets and associated process details when permitted. |
| `curl URL` | Sends an HTTP request and displays the response. |
| `ufw status` | Shows Ubuntu Uncomplicated Firewall status; use only on a system you administer. |
| `systemctl status SERVICE` | Shows the status of a systemd service; availability depends on the Linux environment. |

## 5. Screenshots to add before submission

Add genuine screenshots captured from your own Linux terminal. Suggested files:

1. `screenshots/system-info.png` — output of `uname -a`, `df -h`, and `free -h`.
2. `screenshots/setup-success.png` — the setup script completing its health check.
3. `screenshots/health-and-port.png` — successful `curl /health` and `ss -tulpn` output.
4. `screenshots/process-and-logs.png` — process listing and recent app log lines.

Create the folder with `mkdir -p Linux-Server-Setup/screenshots`, save the screenshots there, and commit them to GitHub. Do not use sample or fabricated terminal output as evidence.

## Notes

- This is a learning/demo setup, not a production deployment.
- The service binds to localhost by default and is not exposed publicly.
- `ufw` and `systemctl` may be unavailable or restricted in Codespaces/WSL.
- The script uses a Python virtual environment and does not modify the system Python packages.
