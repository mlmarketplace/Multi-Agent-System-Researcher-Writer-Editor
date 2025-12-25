import unittest
from src.ResearchAgent import (
    BaseAgent,
    ResearchAgent,
    WritingAgent,
    EditingAgent,
    multi_agent_process
)


class TestBaseAgent(unittest.TestCase):
    """Test cases for BaseAgent abstract class."""

    def test_base_agent_is_abstract(self):
        """Test that BaseAgent raises NotImplementedError when run is called."""
        agent = BaseAgent()
        with self.assertRaises(NotImplementedError):
            agent.run("test_input")


class TestResearchAgent(unittest.TestCase):
    """Test cases for ResearchAgent class."""

    def setUp(self):
        """Set up test fixtures."""
        self.agent = ResearchAgent()

    def test_research_agent_inherits_from_base_agent(self):
        """Test that ResearchAgent is a subclass of BaseAgent."""
        self.assertTrue(issubclass(ResearchAgent, BaseAgent))

    def test_run_with_valid_topic(self):
        """Test run method with a valid topic."""
        topic = "Machine Learning"
        result = self.agent.run(topic)
        
        self.assertIsInstance(result, str)
        self.assertIn(topic, result)
        self.assertIn("AI helps automate tasks", result)
        self.assertIn("improves speed", result)
        self.assertIn("reduces errors", result)

    def test_run_with_empty_topic(self):
        """Test run method with an empty topic."""
        topic = ""
        result = self.agent.run(topic)
        
        self.assertIsInstance(result, str)
        self.assertIn("Facts about :", result)

    def test_run_with_special_characters(self):
        """Test run method with special characters in topic."""
        topic = "AI & ML: 2024"
        result = self.agent.run(topic)
        
        self.assertIsInstance(result, str)
        self.assertIn(topic, result)

    def test_run_returns_string(self):
        """Test that run method always returns a string."""
        topics = ["Python", "Data Science", "Neural Networks"]
        for topic in topics:
            result = self.agent.run(topic)
            self.assertIsInstance(result, str)


class TestWritingAgent(unittest.TestCase):
    """Test cases for WritingAgent class."""

    def setUp(self):
        """Set up test fixtures."""
        self.agent = WritingAgent()

    def test_writing_agent_inherits_from_base_agent(self):
        """Test that WritingAgent is a subclass of BaseAgent."""
        self.assertTrue(issubclass(WritingAgent, BaseAgent))

    def test_run_with_valid_research_notes(self):
        """Test run method with valid research notes."""
        research_notes = "AI is powerful and efficient."
        result = self.agent.run(research_notes)
        
        self.assertIsInstance(result, str)
        self.assertIn("Based on research:", result)
        self.assertIn(research_notes, result)
        self.assertIn("transforming industries", result)

    def test_run_with_empty_research_notes(self):
        """Test run method with empty research notes."""
        research_notes = ""
        result = self.agent.run(research_notes)
        
        self.assertIsInstance(result, str)
        self.assertIn("Based on research:", result)

    def test_run_preserves_research_content(self):
        """Test that run method preserves the research notes content."""
        research_notes = "Custom research findings here."
        result = self.agent.run(research_notes)
        
        self.assertIn(research_notes, result)


class TestEditingAgent(unittest.TestCase):
    """Test cases for EditingAgent class."""

    def setUp(self):
        """Set up test fixtures."""
        self.agent = EditingAgent()

    def test_editing_agent_inherits_from_base_agent(self):
        """Test that EditingAgent is a subclass of BaseAgent."""
        self.assertTrue(issubclass(EditingAgent, BaseAgent))

    def test_run_replaces_old_phrase(self):
        """Test run method replaces 'handling routine work' with 'taking over time-consuming tasks'."""
        draft = "AI is handling routine work efficiently."
        result = self.agent.run(draft)
        
        self.assertIsInstance(result, str)
        self.assertIn("taking over time-consuming tasks", result)
        self.assertNotIn("handling routine work", result)

    def test_run_preserves_when_already_optimized(self):
        """Test run method preserves draft when already optimized."""
        draft = "AI is taking over time-consuming tasks efficiently."
        result = self.agent.run(draft)
        
        self.assertEqual(draft, result)
        self.assertIn("taking over time-consuming tasks", result)

    def test_run_with_no_replacement_needed(self):
        """Test run method with draft that doesn't need replacement."""
        draft = "This is a simple text without the phrase."
        result = self.agent.run(draft)
        
        self.assertEqual(draft, result)

    def test_run_with_empty_draft(self):
        """Test run method with empty draft."""
        draft = ""
        result = self.agent.run(draft)
        
        self.assertEqual(draft, result)


class TestMultiAgentProcess(unittest.TestCase):
    """Test cases for multi_agent_process function."""

    def test_multi_agent_process_with_valid_topic(self):
        """Test multi_agent_process with a valid topic."""
        topic = "Deep Learning"
        result = multi_agent_process(topic)
        
        self.assertIsInstance(result, dict)
        self.assertIn("research_output", result)
        self.assertIn("draft_output", result)
        self.assertIn("final_output", result)

    def test_multi_agent_process_output_structure(self):
        """Test that multi_agent_process returns correct output structure."""
        topic = "Natural Language Processing"
        result = multi_agent_process(topic)
        
        # Check all outputs are strings
        self.assertIsInstance(result["research_output"], str)
        self.assertIsInstance(result["draft_output"], str)
        self.assertIsInstance(result["final_output"], str)

    def test_multi_agent_process_pipeline_flow(self):
        """Test that the pipeline flows correctly through all agents."""
        topic = "Computer Vision"
        result = multi_agent_process(topic)
        
        # Research output should contain the topic
        self.assertIn(topic, result["research_output"])
        
        # Draft output should contain research output
        self.assertIn(result["research_output"], result["draft_output"])
        
        # Final output should be edited version of draft
        self.assertIsInstance(result["final_output"], str)
        # Final output should not contain the old phrase if it was in draft
        if "handling routine work" in result["draft_output"]:
            self.assertNotIn("handling routine work", result["final_output"])

    def test_multi_agent_process_with_empty_topic(self):
        """Test multi_agent_process with empty topic."""
        topic = ""
        result = multi_agent_process(topic)
        
        self.assertIsInstance(result, dict)
        self.assertIn("research_output", result)
        self.assertIn("draft_output", result)
        self.assertIn("final_output", result)

    def test_multi_agent_process_final_output_optimized(self):
        """Test that final output contains optimized phrase."""
        topic = "Test Topic"
        result = multi_agent_process(topic)
        
        # The final output should contain the optimized phrase
        self.assertIn("taking over time-consuming tasks", result["final_output"])


if __name__ == "__main__":
    unittest.main()

