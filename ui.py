import streamlit as st
from youtubeanalyzer import build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    layout= "centered",
)
st.title("📽️AI YouTube Video Analyzer")


@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent=get_agent()

#input field for youtube video link
video_url = st.text_input("Enter YouTube Video Link", placeholder="https://www.youtube.com/watch?v=JkaxUblCGz0")#string
button =st.button("Analyze Video") #True/false

if video_url and button:
    with st.spinner("Analyzing Video...."):
        response = agent.run(
            f"Analyze this video: {video_url}",
        )
    
    st.markdown("Analysis Report of Video")
    st.markdown(response.content)