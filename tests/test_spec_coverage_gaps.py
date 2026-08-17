"""Flags drift between the documented API surface
(kaiten_api.json) and the implementation that plain routing/field
tests can't express: operations the spec documents that have no
matching implementation, and vice versa. Matching is by HTTP verb
+ path shape (see ``spec_support.match_operations``).
"""

from __future__ import annotations

import pytest
from spec_support import SpecOperation, match_operations

RESULT = match_operations()

# Resources with zero corresponding group in the supplied spec
# dump — nothing to diff them against, so they're excluded from
# test_spec_conformance.py rather than asserted wrong.
_NO_SPEC_COVERAGE_FILES = {
    "restricted_access_card_files.py",
    "restricted_access_custom_property_files.py",
}


@pytest.mark.parametrize(
    "op",
    RESULT.unmatched_spec,
    ids=[f"{o.group}::{o.op_name}" for o in RESULT.unmatched_spec],
)
def test_documented_operation_is_implemented(op: SpecOperation) -> None:
    pytest.fail(
        f"spec documents {op.verb} {op.path} "
        f"({op.group} - {op.op_name}) but no implemented "
        f"resource method sends a request matching that shape"
    )


def test_no_unexpected_undocumented_implementations() -> None:
    unexpected = [
        m
        for m in RESULT.unmatched_impl
        if m.file not in _NO_SPEC_COVERAGE_FILES
    ]
    assert not unexpected, (
        "implemented resource methods with no matching operation "
        "in the supplied spec: "
        + ", ".join(
            f"{m.verb} {m.path} ({m.file}:{m.class_name}.{m.method})"
            for m in unexpected
        )
    )
