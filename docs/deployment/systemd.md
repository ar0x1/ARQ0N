# systemd Service (Linux)

ARQ0N includes a systemd unit file for running the API server as a managed background service on Linux. This provides automatic startup on boot, crash recovery, and integration with standard Linux service management tools.

## Prerequisites

Before installing the service, ensure that:

1. ARQ0N is installed in a virtual environment at `/opt/arq0n/.venv` (or adjust paths accordingly).
2. A dedicated `arq0n` system user exists (recommended for security).
3. An inference engine (such as Ollama) is running and accessible.

Create the user and installation directory:

```bash
sudo useradd --system --create-home --home-dir /opt/arq0n arq0n
sudo -u arq0n python3 -m venv /opt/arq0n/.venv
sudo -u arq0n git clone https://github.com/ar0x1/ARQ0N.git /opt/arq0n/ARQ0N
cd /opt/arq0n/ARQ0N && sudo -u arq0n uv sync --extra server
```

## Installing the Service

The unit binds `0.0.0.0`, so an **API key is required** — and the unit
declares `EnvironmentFile=/etc/arq0n/env` (no `-` prefix), so it will
**fail to start** until that file exists with a key. Create it first:

```bash
sudo mkdir -p /etc/arq0n
echo "ARQ0N_API_KEY=$(arq0n auth generate-key)" | sudo tee /etc/arq0n/env
sudo chmod 600 /etc/arq0n/env
```

Then copy the unit file, reload the daemon, and enable the service:

```bash
sudo cp deploy/systemd/arq0n.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable arq0n
sudo systemctl start arq0n
```

Clients must send `Authorization: Bearer <key>` on `/v1/*` and `/api/*`
requests. (If you instead bind to `127.0.0.1`, the key is optional and you
can drop the `EnvironmentFile` line.)

Verify it is running:

```bash
sudo systemctl status arq0n
```

## Service File Reference

The provided unit file at `deploy/systemd/arq0n.service`:

```ini
[Unit]
Description=ARQ0N API Server
After=network.target

[Service]
Type=simple
User=arq0n
WorkingDirectory=/opt/arq0n
ExecStart=/opt/arq0n/.venv/bin/arq0n serve --host 0.0.0.0 --port 8000
Restart=on-failure
RestartSec=5
Environment=HOME=/opt/arq0n

[Install]
WantedBy=multi-user.target
```

### `[Unit]` Section

| Directive     | Value              | Description                                                                 |
|---------------|--------------------|-----------------------------------------------------------------------------|
| `Description` | `ARQ0N API Server` | Human-readable name shown in `systemctl status` and logs.              |
| `After`       | `network.target`   | Delays startup until the network stack is available, since the server binds to a network socket and may need to reach a remote engine. |

### `[Service]` Section

| Directive          | Value                                                              | Description                                                                                     |
|--------------------|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| `Type`             | `simple`                                                           | The process started by `ExecStart` is the main service process. systemd considers the service started immediately. |
| `User`             | `arq0n`                                                       | Runs the server as the `arq0n` user rather than root, limiting the blast radius of any security issue. |
| `WorkingDirectory` | `/opt/arq0n`                                                  | Sets the working directory for the process. This is where ARQ0N looks for local files and writes data. |
| `ExecStart`        | `/opt/arq0n/.venv/bin/arq0n serve --host 0.0.0.0 --port 8000` | The command to start the server. Uses the full path to the `arq0n` binary inside the virtual environment. |
| `Restart`          | `on-failure`                                                       | Automatically restarts the service if it exits with a non-zero exit code. Does not restart on clean shutdown (`systemctl stop`). |
| `RestartSec`       | `5`                                                                | Waits 5 seconds before attempting a restart, preventing rapid restart loops if the service crashes immediately on startup. |
| `Environment`      | `HOME=/opt/arq0n`                                             | Sets the `HOME` environment variable so ARQ0N finds its configuration at `~/.arq0n/config.toml` (resolving to `/opt/arq0n/.arq0n/config.toml`). |

### `[Install]` Section

| Directive    | Value               | Description                                                                                 |
|--------------|---------------------|---------------------------------------------------------------------------------------------|
| `WantedBy`   | `multi-user.target` | The service starts when the system reaches multi-user mode (standard boot target for servers). `systemctl enable` creates a symlink under this target. |

## Configuration Options

### Changing the Bind Address and Port

Edit the `ExecStart` line to change the host or port:

```ini
ExecStart=/opt/arq0n/.venv/bin/arq0n serve --host 127.0.0.1 --port 9000
```

!!! tip
    Binding to `127.0.0.1` restricts access to localhost only. Use this when running behind a reverse proxy like Nginx or Caddy.

### Setting the Engine and Model

Pass additional flags to `arq0n serve`:

```ini
ExecStart=/opt/arq0n/.venv/bin/arq0n serve --host 0.0.0.0 --port 8000 --engine ollama --model qwen3:8b
```

### Adding Environment Variables

Add multiple `Environment` directives or use `EnvironmentFile` for complex configurations:

```ini
[Service]
Environment=HOME=/opt/arq0n
Environment=ARQ0N_ENGINE_DEFAULT=vllm
Environment=ARQ0N_OLLAMA_HOST=http://localhost:11434
```

Or load from a file:

```ini
[Service]
EnvironmentFile=/opt/arq0n/.env
```

### Changing the User

If you prefer a different service user, update both the `User` directive and the paths:

```ini
[Service]
User=myuser
WorkingDirectory=/home/myuser/arq0n
ExecStart=/home/myuser/arq0n/.venv/bin/arq0n serve --host 0.0.0.0 --port 8000
Environment=HOME=/home/myuser/arq0n
```

### Using a Configuration File

Ensure the configuration file exists at the path where `HOME` points:

```bash
sudo -u arq0n mkdir -p /opt/arq0n/.arq0n
sudo -u arq0n cp config.toml /opt/arq0n/.arq0n/config.toml
```

The server reads `~/.arq0n/config.toml` on startup, where `~` resolves from the `HOME` environment variable.

## Viewing Logs

ARQ0N logs are captured by journald. View them with `journalctl`:

```bash
# View all logs for the service
sudo journalctl -u arq0n

# Follow logs in real time
sudo journalctl -u arq0n -f

# View logs since the last boot
sudo journalctl -u arq0n -b

# View logs from the last hour
sudo journalctl -u arq0n --since "1 hour ago"

# View only error-level messages
sudo journalctl -u arq0n -p err
```

## Managing the Service

### Start, Stop, and Restart

```bash
# Start the service
sudo systemctl start arq0n

# Stop the service
sudo systemctl stop arq0n

# Restart the service (stop + start)
sudo systemctl restart arq0n

# Reload configuration without full restart (sends SIGHUP)
sudo systemctl reload-or-restart arq0n
```

### Check Status

```bash
sudo systemctl status arq0n
```

Example output:

```
● arq0n.service - ARQ0N API Server
     Loaded: loaded (/etc/systemd/system/arq0n.service; enabled; preset: enabled)
     Active: active (running) since Fri 2026-02-21 10:00:00 UTC; 2h ago
   Main PID: 12345 (arq0n)
      Tasks: 4 (limit: 4915)
     Memory: 256.0M
        CPU: 1min 23s
     CGroup: /system.slice/arq0n.service
             └─12345 /opt/arq0n/.venv/bin/python /opt/arq0n/.venv/bin/arq0n serve --host 0.0.0.0 --port 8000
```

### Enable and Disable on Boot

```bash
# Enable automatic start on boot
sudo systemctl enable arq0n

# Disable automatic start on boot
sudo systemctl disable arq0n
```

### Apply Changes After Editing the Unit File

After modifying `/etc/systemd/system/arq0n.service`, reload the systemd daemon and restart the service:

```bash
sudo systemctl daemon-reload
sudo systemctl restart arq0n
```

## Running Alongside Ollama

If Ollama is also managed via systemd, you can add an ordering dependency so the ARQ0N service waits for Ollama to start:

```ini
[Unit]
Description=ARQ0N API Server
After=network.target ollama.service
Requires=ollama.service
```

| Directive  | Description                                                              |
|------------|--------------------------------------------------------------------------|
| `After`    | Ensures ARQ0N starts after Ollama.                                  |
| `Requires` | If Ollama fails to start, ARQ0N will not start either.              |

!!! note
    Use `Wants` instead of `Requires` if you want ARQ0N to start even when Ollama is unavailable (for example, if you plan to start Ollama manually later).
