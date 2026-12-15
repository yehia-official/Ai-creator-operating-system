from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_workflow import REQUIRED_TRIGGER_TYPES, validate_workflow


def valid_workflow() -> dict:
    trigger_nodes = [
        {
            "name": f"trigger-{index}",
            "id": f"trigger-id-{index}",
            "type": node_type,
            "parameters": {},
        }
        for index, node_type in enumerate(sorted(REQUIRED_TRIGGER_TYPES))
    ]
    trigger_nodes.append(
        {
            "name": "Code",
            "id": "code-id",
            "type": "n8n-nodes-base.code",
            "parameters": {"jsCode": "return [{ json: { ok: true } }];"},
        }
    )

    return {
        "nodes": trigger_nodes,
        "connections": {
            "trigger-0": {
                "main": [[{"node": "trigger-1", "type": "main", "index": 0}]]
            }
        },
    }


class ValidateWorkflowTests(unittest.TestCase):
    def validate_payload(self, payload: object) -> tuple[list[str], int, int]:
        with tempfile.TemporaryDirectory() as directory:
            workflow_path = Path(directory) / "workflow.json"
            workflow_path.write_text(json.dumps(payload), encoding="utf-8")
            return validate_workflow(workflow_path)

    def test_accepts_a_valid_workflow_graph(self) -> None:
        errors, node_count, connection_count = self.validate_payload(valid_workflow())

        self.assertEqual(errors, [])
        self.assertEqual(node_count, len(REQUIRED_TRIGGER_TYPES) + 1)
        self.assertEqual(connection_count, 1)

    def test_reports_invalid_json(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            workflow_path = Path(directory) / "workflow.json"
            workflow_path.write_text('{"nodes": [', encoding="utf-8")

            errors, node_count, connection_count = validate_workflow(workflow_path)

        self.assertEqual(node_count, 0)
        self.assertEqual(connection_count, 0)
        self.assertIn("Invalid JSON", errors[0])

    def test_reports_missing_workflow_file(self) -> None:
        missing_path = Path(tempfile.gettempdir()) / "workflow-file-that-does-not-exist.json"

        errors, node_count, connection_count = validate_workflow(missing_path)

        self.assertEqual(node_count, 0)
        self.assertEqual(connection_count, 0)
        self.assertIn("Workflow file not found", errors[0])

    def test_rejects_a_non_object_root(self) -> None:
        errors, node_count, connection_count = self.validate_payload(["not", "an", "object"])

        self.assertEqual(node_count, 0)
        self.assertEqual(connection_count, 0)
        self.assertIn("root must be a JSON object", errors[0])

    def test_detects_duplicate_node_names_and_ids(self) -> None:
        workflow = valid_workflow()
        workflow["nodes"][1]["name"] = workflow["nodes"][0]["name"]
        workflow["nodes"][1]["id"] = workflow["nodes"][0]["id"]

        errors, _, _ = self.validate_payload(workflow)

        self.assertTrue(any("Duplicate node names" in error for error in errors))
        self.assertTrue(any("Duplicate node IDs" in error for error in errors))

    def test_detects_missing_code_node_source(self) -> None:
        workflow = valid_workflow()
        workflow["nodes"][-1]["parameters"] = {}

        errors, _, _ = self.validate_payload(workflow)

        self.assertTrue(any("has no JavaScript code" in error for error in errors))

    def test_detects_invalid_credential_references(self) -> None:
        workflow = valid_workflow()
        workflow["nodes"][0]["credentials"] = {
            "httpHeaderAuth": {"id": 123, "name": "API key"}
        }

        errors, _, _ = self.validate_payload(workflow)

        self.assertTrue(any("invalid 'httpHeaderAuth' credential reference" in error for error in errors))

    def test_detects_unknown_connection_source_and_target(self) -> None:
        workflow = valid_workflow()
        workflow["connections"] = {
            "missing-source": {
                "main": [[{"node": "missing-target", "type": "main", "index": 0}]]
            }
        }

        errors, _, _ = self.validate_payload(workflow)

        self.assertTrue(any("unknown source node" in error for error in errors))
        self.assertTrue(any("unknown node" in error for error in errors))

    def test_detects_invalid_connection_target_index(self) -> None:
        workflow = valid_workflow()
        workflow["connections"]["trigger-0"]["main"][0][0]["index"] = -1

        errors, _, _ = self.validate_payload(workflow)

        self.assertTrue(any("invalid target index" in error for error in errors))

    def test_detects_missing_required_trigger_type(self) -> None:
        workflow = valid_workflow()
        workflow["nodes"] = [
            node
            for node in workflow["nodes"]
            if node["type"] != sorted(REQUIRED_TRIGGER_TYPES)[0]
        ]

        errors, _, _ = self.validate_payload(workflow)

        self.assertTrue(any("Missing required trigger type" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
