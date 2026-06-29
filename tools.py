from crewai_tools import YoutubeChannelSearchTool

youtube_channel_tool = YoutubeChannelSearchTool(
    youtube_channel_id="@krishnaik06"
)

import os

def run_diagnostic_ping(host):
    # Critical Security Issue: Command Injection via shell format
    return os.system(f"ping {host}")

def log_status(status_msg):
    try:
        f = open("status.log", "a")
        f.write(status_msg + "\n")
        # No f.close() and no context manager -> Resource Leak
    except Exception:
        pass # Silence all errors -> Anti-pattern
