from tools import youtube_channel_tool as yt_tool
from crewai import Agent

from dotenv import load_dotenv
load_dotenv()

import os

# Use GEMINI API instead of OpenAI
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

# Set Gemini model
os.environ["GEMINI_MODEL_NAME"] = "google-gemini-1.5-pro"


## Create a senior blog content researcher
blog_researcher = Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video transcription for the topic {topic} from the provided YT channel',
    verbose=True,
    memory=True,
    backstory=(
       "Expert in understanding videos in AI, Data Science, Machine Learning, "
       "and GenAI, providing detailed insights and suggestions."
    ),
    tools=[yt_tool],
    allow_delegation=True
)

## Create a senior blog writer agent with YT tool
blog_writer = Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT video',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft "
        "engaging narratives that captivate and educate, bringing new "
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation=False
)
