import unittest
from actions.agent_task import AgentTaskController, TaskStateEnum

class TestUniversalOrchestration(unittest.TestCase):
    def test_heuristic_plan_terminal(self):
        controller = AgentTaskController(goal="run command echo 'Hello Terminal'")
        controller._generate_plan()
        self.assertGreater(len(controller.ctx.plan), 0)
        first_step = controller.ctx.plan[0]
        self.assertEqual(first_step.action, "terminal_agent")
        self.assertEqual(first_step.arguments.get("action"), "run_command")

    def test_heuristic_plan_network(self):
        controller = AgentTaskController(goal="check open listening ports on my computer")
        controller._generate_plan()
        self.assertGreater(len(controller.ctx.plan), 0)
        first_step = controller.ctx.plan[0]
        self.assertEqual(first_step.action, "terminal_agent")
        self.assertEqual(first_step.arguments.get("action"), "network_info")

    def test_heuristic_plan_windows(self):
        controller = AgentTaskController(goal="list open windows on desktop")
        controller._generate_plan()
        self.assertGreater(len(controller.ctx.plan), 0)
        first_step = controller.ctx.plan[0]
        self.assertEqual(first_step.action, "computer_control")
        self.assertEqual(first_step.arguments.get("action"), "list_windows")

