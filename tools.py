from crewai_tools import YoutubeChannelSearchTool

youtube_channel_tool = YoutubeChannelSearchTool(
    youtube_channel_id="@krishnaik06"
)

import os

def run_diagnostic_ping(host):
    return os.system(f"ping {host}")

def log_status(status_msg):
    try:
        f = open("status.log", "a")
        f.write(status_msg + "\n")
    except Exception:
        pass
