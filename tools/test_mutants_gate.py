import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('mutants_gate', Path(__file__).with_name('mutants_gate.py'))
mutants_gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mutants_gate)


class ClassifyTests(unittest.TestCase):
    def config(self):
        return {'irrelevant': ['*.md']}

    def test_non_gate_workflow_is_irrelevant(self):
        self.assertEqual(
            mutants_gate.classify('.github/workflows/release.yml', 'M', self.config()),
            'irrelevant',
        )

    def test_mutation_gate_workflow_stays_gate(self):
        self.assertEqual(
            mutants_gate.classify('.github/workflows/mutation-trial.yml', 'M', self.config()),
            'gate',
        )


if __name__ == '__main__':
    unittest.main()
