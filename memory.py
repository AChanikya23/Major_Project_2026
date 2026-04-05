class SharedMemory:
    def __init__(self):
        self.context = {}
        self.feedback_history = []
        self.evolution_log = []

    def save(self, key, value):
        self.context[key] = value

    def load(self, key):
        return self.context.get(key)

    def add_feedback(self, agent_name, feedback):
        """Logs feedback to help agents evolve strategies."""
        entry = {"agent": agent_name, "feedback": feedback}
        self.feedback_history.append(entry)
        # In a fully realized system, this would trigger prompt optimization
        print(f"[{agent_name} Memory Updated]: Feedback stored.")

    def get_evolution_insight(self):
        """Retrieves past feedback to refine current execution."""
        if not self.feedback_history:
            return "No prior feedback. Proceed with standard protocol."
        return f"Consider previous feedback: {self.feedback_history[-1]['feedback']}"
        