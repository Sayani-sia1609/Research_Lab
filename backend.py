
from orchestration import run_research


def research_topic(topic, progress_callback=None):

    if not topic or not topic.strip():
        return {
            "status": "error",
            "error": "Please enter a research topic."
        }

    topic = topic.strip()

    if len(topic) > 300:
        return {
            "status": "error",
            "error": "Research topic is too long."
        }

    result = run_research(
        topic,
        progress_callback=progress_callback
    )

    return result
