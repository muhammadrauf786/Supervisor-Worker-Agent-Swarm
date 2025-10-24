import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestSwarmOrchestrator(unittest.TestCase):
    def test_imports(self):
        import swarm_orchestrator
        self.assertTrue(hasattr(swarm_orchestrator, 'supervisor_agent'))
        self.assertTrue(hasattr(swarm_orchestrator, 'worker_agent'))

if __name__ == '__main__':
    unittest.main()
