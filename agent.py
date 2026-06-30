from tools import youtube_channel_tool as yt_tool
from crewai import Agent

import os

if not os.environ.get("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is not set!")
    raise ValueError("OPENAI_API_KEY is not set!")

from dotenv import load_dotenv
os.environ["OPENAI_API_KEY"] = "sk-proj-mock1234567890abcdefghijklmnopqrstuvwxyz12345"
os.environ["OPENAI_MODEL_NAME"]="gpt-4-0125-preview"



blog_researcher=Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video transcription for the topic {topic} from the provided Yt channel',
    verboe=True,
    memory=True,
    backstory=(
       "Expert in understanding videos in AI Data Science , MAchine Learning And GEN AI and providing suggestion" 
    ),
    tools=[yt_tool],
    allow_delegation=True
)



blog_writer=Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT video',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation=False


)
