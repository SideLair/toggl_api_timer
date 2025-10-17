#!/usr/bin/env python3
"""
Toggl Timer CLI Script

A simple command-line tool for starting and stopping time entries in Toggl Track.
Requires TOGGL_API_TOKEN environment variable to be set with your Toggl API token.

Usage:
    python toggl_timer.py --action start --workspace_id 12345 --description "Working on project"
    python toggl_timer.py --action stop --workspace_id 12345
"""

import argparse
import requests
import sys
import os
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime, timezone
from base64 import b64encode

class TogglTimer:
    """
    A class to interact with the Toggl Track API for managing time entries.
    
    Attributes:
        api_token (str): The Toggl API token for authentication
        base_url (str): Base URL for Toggl API v9
        headers (dict): HTTP headers including authorization for API requests
    """
    
    def __init__(self, api_token):
        """
        Initialize the TogglTimer with API credentials.
        
        Args:
            api_token (str): Your Toggl API token
        """
        api_creds = f"{api_token}:api_token".encode("ascii")
        self.api_token = api_token
        self.base_url = "https://api.track.toggl.com/api/v9"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Basic %s" % b64encode(api_creds).decode("ascii")
        }
    
    def start_timer(self, workspace_id, description):
        """
        Start a new time entry in the specified workspace.
        
        Args:
            workspace_id (str): The Toggl workspace ID
            description (str): Description for the time entry
            
        Returns:
            bool: True if timer started successfully, False otherwise
        """
        url = f"{self.base_url}/workspaces/{workspace_id}/time_entries"
        payload = {
            "created_with": "toggl_timer_script.py",
            "description": description,
            "duration" : -1,  # -1 indicates a running timer
            "start": datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
            "workspace_id": int(workspace_id)
        }
        
        response = requests.post(url, json=payload, headers=self.headers)
        
        if response.status_code == 200:
            print(f"Timer started: {description}")
            return True
        else:
            print(f"Error starting timer: {response.status_code} - {response.text}")
            return False
    
    def _stop_current_timer(self):
        """
        Internal method to stop current running timer without workspace_id requirement.
        
        Returns:
            bool: True if timer stopped successfully, False otherwise
        """
        url = f"{self.base_url}/me/time_entries/current"
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            data = response.json()
            if data:  # If there's a running timer
                time_entry_id = data["id"]
                workspace_id = data["workspace_id"]
                
                # Stop the timer by sending PATCH request to the stop endpoint
                stop_url = f"{self.base_url}/workspaces/{workspace_id}/time_entries/{time_entry_id}/stop"
                stop_response = requests.patch(stop_url, headers=self.headers)
                
                if stop_response.status_code == 200:
                    print(f"Previous timer stopped: {data.get('description', 'No description')}")
                    return True
        return False
    
    def stop_timer(self, workspace_id):
        """
        Public method to stop the currently running timer.
        
        Args:
            workspace_id (str): The Toggl workspace ID (not used in current implementation)
            
        Returns:
            bool: True if timer stopped successfully, False otherwise
        """
        success = self._stop_current_timer()
        if not success:
            print("No running timer found")
        return success

def main():
    """
    Main function that handles command-line arguments and executes timer operations.
    """
    parser = argparse.ArgumentParser(description="Simple Toggl timer control")
    parser.add_argument("--action", "-a", choices=["start", "stop"], help="Action to perform")
    parser.add_argument("--workspace_id", "-wid", help="Toggl workspace ID")
    parser.add_argument("--description", "-d", default="", help="Time entry description (required for start)")
    parser.add_argument("--ignore_stopped", "-ig", choices=["True", "False"], default="False", help="Suppres about not existing running timer")
    
    args = parser.parse_args()
    print(f"Arguments: {args}")

    # Get API token from environment variable
    env_path = Path(__file__).resolve().parent / ".env"
    load_dotenv(env_path)
    api_token = os.getenv("TOGGL_API_TOKEN")
    if not api_token:
        print("Error: TOGGL_API_TOKEN environment variable not set")
        sys.exit(1)
    
    # Validate required arguments
    if args.action == "start" and not args.description:
        print("Error: Description is required when starting a timer")
        sys.exit(2)
    
    # Initialize Toggl timer and perform the requested action
    toggl = TogglTimer(api_token)
    
    if args.action == "start":
        success = toggl.start_timer(args.workspace_id, args.description)
    else:
        success = toggl.stop_timer(args.workspace_id)

    # Not running timer warning suppresion
    success = success or (args.ignore_stopped == "True")
    
    # Exit with appropriate status code
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()