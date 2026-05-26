# CPOS Neko Avatar

A sentient desktop mascot that reflects the status of your remote AI agent.

## Features
- **Remote Sync**: Automatically fetches intelligence logs from your VPS via SCP.
- **Dynamic States**: The mascot changes its behavior (Idle, Walk, Work, Error) based on real-time agent activity.
- **Custom Themes**: Supports both high-tech ASCII art and custom PNG/GIF images.
- **Cross-Platform**: Works on Windows and Linux (with Tkinter).

## Setup

### 1. Requirements
- Python 3.x
- Tkinter (`pip install tk` or `sudo apt install python3-tk`)
- SSH access to your remote server.

### 2. Custom Images (Optional)
Place your 64x64 PNG files in the `assets/` directory:
- `neko_idle.png`
- `neko_sleep.png`
- `neko_walk.png`
- `neko_work.png`
- `neko_error.png`

If no images are found, the avatar defaults to color-coded ASCII art.

### 3. Run
Connect your avatar to your remote agent's logs:
```bash
python neko_avatar.py --host user@your-vps-ip --path /path/to/intelligence.json
```

## How it works
The avatar parses the "Journal" entries of the CPOS reports. If the agent is busy (many log entries), the mascot enters "Work" mode. If the agent is quiet, the mascot falls asleep.

## License
MIT
