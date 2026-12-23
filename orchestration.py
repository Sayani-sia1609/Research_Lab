
from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)


def run_research(topic: str, progress_callback=None):

    def update(message):
        if progress_callback:
            progress_callback(message)

    try:
        # STEP 1: SEARCH
        update("Search agent is collecting information...")

        search_agent = build_search_agent()

        search_result = search_agent.invoke({
            "messages": [
                ("user",
                 f"Find recent, reliable and detailed information about: {topic}")
            ]
        })

        search_output = search_result["messages"][-1].content

        # STEP 2: READER
        update("Reader agent is analysing the sources...")

        reader_agent = build_reader_agent()

        reader_result = reader_agent.invoke({
            "messages": [
                ("user",
                 f"Analyse this research material:\n{search_output}")
            ]
        })

        reader_output = reader_result["messages"][-1].content

        # STEP 3: WRITER
        update("Writer agent is preparing the research report...")

        writer_result = writer_chain.invoke({
            "topic": topic,
            "research": reader_output
        })

        # Handle different LangChain output types
        if hasattr(writer_result, "content"):
            report = writer_result.content
        else:
            report = str(writer_result)

        # STEP 4: CRITIC
        update("Critic agent is reviewing the report...")

        critic_result = critic_chain.invoke({
            "topic": topic,
            "report": report
        })

        if hasattr(critic_result, "content"):
            critique = critic_result.content
        else:
            critique = str(critic_result)

        update("Research completed successfully!")

        return {
            "topic": topic,
            "research": reader_output,
            "report": report,
            "critique": critique,
            "status": "success"
        }

    except Exception as e:
        return {
            "topic": topic,
            "error": str(e),
            "status": "error"
        }
