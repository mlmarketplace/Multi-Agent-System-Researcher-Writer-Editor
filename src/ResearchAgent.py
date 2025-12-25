class ResearchAgent:
    def run(self, topic):
        """Simulate collecting research notes."""
        return f"Facts about {topic}: AI helps automate tasks, improves speed, and reduces errors."


class WritingAgent:
    def run(self, research_notes):
        """Turn research into paragraph-style content."""
        return f"Based on research: {research_notes} It is transforming industries by handling routine work efficiently."


class EditingAgent:
    def run(self, draft):
        """Improve clarity by rewriting the draft."""
        improved = draft.replace("handling routine work", "taking over time-consuming tasks")
        return improved


# --- Multi-agent pipeline ---
def multi_agent_process(topic):
    researcher = ResearchAgent()
    writer = WritingAgent()
    editor = EditingAgent()

    notes = researcher.run(topic)
    draft = writer.run(notes)
    final = editor.run(draft)

    return {
        "research_output": notes,
        "draft_output": draft,
        "final_output": final
    }

# Example usage
result = multi_agent_process("Agentic AI")
print(result)
# Optimize by using __slots__ to reduce memory overhead,
# unifying Agent interface for potential extension, 
# and leveraging f-string improvements for clarity.

class BaseAgent:
    __slots__ = ()

    def run(self, input_data):
        raise NotImplementedError("Subclasses should implement this!")


class ResearchAgent(BaseAgent):
    __slots__ = ()

    def run(self, topic):
        return (
            f"Facts about {topic}: AI helps automate tasks, "
            f"improves speed, and reduces errors."
        )


class WritingAgent(BaseAgent):
    __slots__ = ()

    def run(self, research_notes):
        return (
            f"Based on research: {research_notes} "
            f"It is transforming industries by taking over time-consuming tasks efficiently."
        )


class EditingAgent(BaseAgent):
    __slots__ = ()

    def run(self, draft):
        # Optimized to avoid unnecessary string creation if replacement is not needed
        if "taking over time-consuming tasks" not in draft:
            improved = draft.replace(
                "handling routine work", "taking over time-consuming tasks"
            )
        else:
            improved = draft
        return improved


def multi_agent_process(topic):
    # Use tuple unpacking and list comprehension for scalability
    agents = (ResearchAgent(), WritingAgent(), EditingAgent())
    steps = [topic]
    for agent in agents:
        steps.append(agent.run(steps[-1]))
    return {
        "research_output": steps[1],
        "draft_output": steps[2],
        "final_output": steps[3]
    }

# Example usage
if __name__ == "__main__":
    result = multi_agent_process("Agentic AI")
    print(result)
