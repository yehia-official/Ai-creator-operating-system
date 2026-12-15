#!/usr/bin/env python3
"""Run structural checks against the exported n8n workflow before it is shared."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

DEFAULT_WORKFLOW = (
    Path(__file__).resolve().parents[1]
    / "workflow"
    / "ai-creator-operating-system.json"
)
REQUIRED_TRIGGER_TYPES = {
    "n8n-nodes-base.manualTrigger",
    "n8n-nodes-base.scheduleTrigger",
    "n8n-nodes-base.webhook",
    "n8n-nodes-base.errorTrigger",
}


def validate_workflow(path: Path) -> tuple[list[str], int, int]:
    errors: list[str] = []

    try:
        with path.open("r", encoding="utf-8") as workflow_file:
            workflow: Any = json.load(workflow_file)
    except FileNotFoundError:
        return [f"Workflow file not found: {path}"], 0, 0
    except json.JSONDecodeError as exc:
        return [
            f"Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ], 0, 0

    if not isinstance(workflow, dict):
        return ["The workflow root must be a JSON object."], 0, 0

    nodes = workflow.get("nodes")
    connections = workflow.get("connections")

    if not isinstance(nodes, list) or not nodes:
        return ["The workflow must contain a non-empty 'nodes' array."], 0, 0
    if not isinstance(connections, dict):
        errors.append("The workflow must contain a 'connections' object.")
        connections = {}

    names: list[str] = []
    ids: list[str] = []
    node_types: set[str] = set()

    for position, node in enumerate(nodes):
        label = f"nodes[{position}]"

        if not isinstance(node, dict):
            errors.append(f"{label} must be an object.")
            continue

        name = node.get("name")
        node_id = node.get("id")
        node_type = node.get("type")

        if not isinstance(name, str) or not name.strip():
            errors.append(f"{label} is missing a non-empty name.")
        else:
            names.append(name)

        if not isinstance(node_id, str) or not node_id.strip():
            errors.append(f"{label} is missing a non-empty id.")
        else:
            ids.append(node_id)

        if not isinstance(node_type, str) or not node_type.strip():
            errors.append(f"{label} is missing a non-empty type.")
        else:
            node_types.add(node_type)

        parameters = node.get("parameters", {})
        if not isinstance(parameters, dict):
            errors.append(f"{label} ({name or 'unnamed'}) has invalid parameters.")

        if node_type == "n8n-nodes-base.code":
            code = parameters.get("jsCode") if isinstance(parameters, dict) else None
            if not isinstance(code, str) or not code.strip():
                errors.append(f"{label} ({name or 'unnamed'}) has no JavaScript code.")

        credentials = node.get("credentials", {})
        if not isinstance(credentials, dict):
            errors.append(f"{label} ({name or 'unnamed'}) has invalid credentials.")
        else:
            for credential_type, reference in credentials.items():
                if (
                    not isinstance(reference, dict)
                    or not isinstance(reference.get("id"), str)
                    or not isinstance(reference.get("name"), str)
                ):
                    errors.append(
                        f"{label} ({name or 'unnamed'}) has an invalid "
                        f"{credential_type!r} credential reference."
                    )

    duplicate_names = sorted(
        name for name, count in Counter(names).items() if count > 1
    )
    duplicate_ids = sorted(node_id for node_id, count in Counter(ids).items() if count > 1)

    if duplicate_names:
        errors.append("Duplicate node names: " + ", ".join(duplicate_names))
    if duplicate_ids:
        errors.append("Duplicate node IDs: " + ", ".join(duplicate_ids))

    name_set = set(names)
    for required_type in sorted(REQUIRED_TRIGGER_TYPES):
        if required_type not in node_types:
            errors.append(f"Missing required trigger type: {required_type}")

    connection_count = 0

    for source_name, outputs_by_type in connections.items():
        if source_name not in name_set:
            errors.append(f"Connections reference an unknown source node: {source_name}")
        if not isinstance(outputs_by_type, dict):
            errors.append(f"Connections for {source_name!r} must be an object.")
            continue

        for output_type, output_groups in outputs_by_type.items():
            if not isinstance(output_groups, list):
                errors.append(
                    f"Connections for {source_name!r}.{output_type} must be an array."
                )
                continue

            for output_index, group in enumerate(output_groups):
                if not isinstance(group, list):
                    errors.append(
                        f"Connection group {source_name!r}.{output_type}[{output_index}] "
                        "must be an array."
                    )
                    continue

                for connection in group:
                    connection_count += 1
                    if not isinstance(connection, dict):
                        errors.append(
                            f"Invalid connection from {source_name!r} "
                            f"({output_type}[{output_index}])."
                        )
                        continue

                    target_name = connection.get("node")
                    if not isinstance(target_name, str) or target_name not in name_set:
                        errors.append(
                            f"Connection from {source_name!r} points to an "
                            f"unknown node: {target_name!r}."
                        )

                    if not isinstance(connection.get("type"), str):
                        errors.append(
                            f"Connection from {source_name!r} has no valid output type."
                        )

                    target_index = connection.get("index")
                    if not isinstance(target_index, int) or isinstance(target_index, bool) or target_index < 0:
                        errors.append(
                            f"Connection from {source_name!r} to {target_name!r} "
                            "has an invalid target index."
                        )

    return errors, len(nodes), connection_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "workflow",
        nargs="?",
        type=Path,
        default=DEFAULT_WORKFLOW,
        help="Path to an exported n8n workflow JSON file.",
    )
    args = parser.parse_args()

    errors, node_count, connection_count = validate_workflow(args.workflow)

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print(
        f"Workflow validation passed: {node_count} nodes, "
        f"{connection_count} connections."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
