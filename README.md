# Toggl Timer CLI

A simple command-line tool for starting and stopping time entries in Toggl Track using the Toggl API v9.

## Features

- Start time entries with custom descriptions
- Stop currently running timers
- Simple command-line interface
- Secure API token authentication via environment variables

## Prerequisites

- Python 3.6+
- `requests` library
- Toggl Track account with API token

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd toggl_api_timer
   ```

2. Install required dependencies:
   ```bash
   pip install requests
   ```

3. Set up your Toggl API token as an environment variable:
   ```bash
   export TOGGL_API_TOKEN="your_toggl_api_token_here"
   ```

## Usage

### Starting a Timer

```bash
python toggl_timer.py --action start --workspace_id YOUR_WORKSPACE_ID --description "Working on project"
```

### Stopping a Timer

```bash
python toggl_timer.py --action stop --workspace_id YOUR_WORKSPACE_ID
```

### Command Line Arguments

- `--action` or `-a`: Action to perform (`start` or `stop`)
- `--workspace_id` or `-wid`: Your Toggl workspace ID
- `--description` or `-d`: Description for the time entry (required for start action)

### Finding Your Workspace ID

You can find your workspace ID by:
1. Logging into your Toggl Track account
2. Going to your workspace settings
3. The workspace ID will be visible in the URL or settings

## API Token Setup

1. Log into your Toggl Track account
2. Go to Profile Settings
3. Scroll down to API Token section
4. Copy your API token
5. Set it as an environment variable:
   ```bash
   export TOGGL_API_TOKEN="your_token_here"
   ```

## Examples

```bash
# Start a timer for development work
python toggl_timer.py -a start -wid 1234567 -d "Developing new feature"

# Stop the currently running timer
python toggl_timer.py -a stop -wid 1234567
```

## Error Handling

The script provides clear error messages for common issues:
- Missing API token
- Missing required arguments
- API request failures

## Requirements

- Python 3.6+
- requests

## License

This project is open source. Feel free to use and modify as needed.