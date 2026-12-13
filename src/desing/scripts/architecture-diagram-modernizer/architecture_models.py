from dataclasses import dataclass


@dataclass
class ArchitectureNode:

    id: str

    label: str

    x: int

    y: int

    width: int

    height: int

    layer: str


@dataclass
class ArchitectureEdge:

    source: str

    target: str

    relationship: str


@dataclass
class ArrowHead:

    x: int

    y: int

    angle: float

    arrow_type: str


@dataclass
class CoverageReport:

    total_boxes: int

    total_connectors: int

    resolved_connectors: int

    orthogonal_paths: int

    arrowheads_detected: int

    open_arrowheads: int

    closed_arrowheads: int

    duplicate_edges_removed: int

    coverage_percentage: float

    execution_time_ms: float

    validation_errors: int