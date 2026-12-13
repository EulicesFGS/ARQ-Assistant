"""Conservative, reviewable geometric reconstruction of raster diagrams."""

from __future__ import annotations

import math
import shutil
import subprocess
from collections import deque
from pathlib import Path

import cv2
import numpy as np

from .model import Diagram, Edge, Node


def _rectangles(image: np.ndarray) -> list[tuple[int, int, int, int]]:
    height, width = image.shape[:2]
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 35, 110)
    edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    boxes: list[tuple[int, int, int, int]] = []
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        if w < 60 or h < 35 or w * h > 0.96 * width * height:
            continue
        if w / h > 12 or h / w > 12:
            continue
        area = abs(cv2.contourArea(contour))
        if area < 0.8 * w * h:
            continue
        if any(abs(x - bx) <= 5 and abs(y - by) <= 5
               and abs(w - bw) <= 10 and abs(h - bh) <= 10
               for bx, by, bw, bh in boxes):
            continue
        boxes.append((x, y, w, h))
    return sorted(boxes, key=lambda box: (box[1], box[0], -box[2] * box[3]))


def _contained(inner: tuple[int, int, int, int], outer: tuple[int, int, int, int]) -> bool:
    x, y, w, h = inner
    ox, oy, ow, oh = outer
    return (x >= ox - 2 and y >= oy - 2 and x + w <= ox + ow + 2
            and y + h <= oy + oh + 2 and w * h < ow * oh * 0.9)


def _box_iou(first: tuple[int, int, int, int],
             second: tuple[int, int, int, int]) -> float:
    ax, ay, aw, ah = first
    bx, by, bw, bh = second
    intersection = max(0, min(ax + aw, bx + bw) - max(ax, bx)) * max(
        0, min(ay + ah, by + bh) - max(ay, by)
    )
    union = aw * ah + bw * bh - intersection
    return intersection / union if union else 0


def _background_containers(image: np.ndarray,
                           boxes: list[tuple[int, int, int, int]]) -> list[tuple[int, int, int, int]]:
    height, width = image.shape[:2]
    small = cv2.resize(image, (max(width // 4, 1), max(height // 4, 1)))
    small_height, small_width = small.shape[:2]
    colors, counts = np.unique((small // 16).reshape((-1, 3)), axis=0, return_counts=True)
    candidates: list[tuple[int, int, int, int]] = []
    scores: list[float] = []
    for tolerance in (6, 10):
        for index in np.argsort(counts)[-24:]:
            color = colors[index].astype(int) * 16 + 8
            low = np.maximum(color - tolerance, 0).astype(np.uint8)
            high = np.minimum(color + tolerance, 255).astype(np.uint8)
            mask = cv2.inRange(small, low, high)
            mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:
                x, y, w, h = cv2.boundingRect(contour)
                area_ratio = cv2.contourArea(contour) / max(w * h, 1)
                if w * h > 0.9 * small_width * small_height or area_ratio < 0.7:
                    continue
                box = (round(x * width / small_width), round(y * height / small_height),
                       round(w * width / small_width), round(h * height / small_height))
                if box[0] == 0 or box[1] == 0 or box[0] + box[2] >= width or box[1] + box[3] >= height:
                    continue
                children = [child for child in boxes if _contained(child, box)]
                if len(children) < 2 or box[2] < 1.1 * max(child[2] for child in children) \
                        or box[3] < 1.1 * max(child[3] for child in children):
                    continue
                duplicate = next((i for i, other in enumerate(candidates)
                                  if _box_iou(box, other) >= 0.9), None)
                if duplicate is None:
                    candidates.append(box)
                    scores.append(area_ratio)
                elif area_ratio > scores[duplicate]:
                    candidates[duplicate] = box
                    scores[duplicate] = area_ratio
    return candidates


def _ocr(image: np.ndarray, language: str, executable: str) -> str:
    ok, encoded = cv2.imencode(".png", image)
    if not ok:
        raise ValueError("Could not encode the image for OCR.")
    process = subprocess.run(
        [executable, "stdin", "stdout", "-l", language, "--psm", "6"],
        input=encoded.tobytes(), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        check=False, timeout=60,
    )
    if process.returncode:
        raise RuntimeError(f"Tesseract failed: {process.stderr.decode('utf-8', errors='replace').strip()}")
    return " ".join(process.stdout.decode("utf-8", errors="replace").split())


def _distance_to_border(point: tuple[int, int], box: tuple[int, int, int, int]) -> float:
    x, y = point
    bx, by, bw, bh = box
    if bx <= x <= bx + bw and by <= y <= by + bh:
        return min(x - bx, bx + bw - x, y - by, by + bh - y)
    dx = max(bx - x, 0, x - bx - bw)
    dy = max(by - y, 0, y - by - bh)
    return math.hypot(dx, dy)


def _inside(point: tuple[int, int], box: tuple[int, int, int, int], margin: int = 4) -> bool:
    x, y = point
    bx, by, bw, bh = box
    return bx + margin < x < bx + bw - margin and by + margin < y < by + bh - margin


def _near_border(segment: tuple[int, int, int, int], box: tuple[int, int, int, int],
                 tolerance: int = 4) -> bool:
    x1, y1, x2, y2 = segment
    x, y, w, h = box
    horizontal = abs(y1 - y2) <= 3
    if horizontal:
        return (abs(y1 - y) <= tolerance or abs(y1 - y - h) <= tolerance) and x - 5 <= min(x1, x2) <= x + w + 5 and x - 5 <= max(x1, x2) <= x + w + 5
    return (abs(x1 - x) <= tolerance or abs(x1 - x - w) <= tolerance) and y - 5 <= min(y1, y2) <= y + h + 5 and y - 5 <= max(y1, y2) <= y + h + 5


def _container_border_coordinates(
    segments: list[tuple[int, int, int, int]],
    box: tuple[int, int, int, int],
    vertical: bool,
) -> list[int]:
    x, y, width, height = box
    axis_start, axis_end = (y, y + height) if vertical else (x, x + width)
    span = axis_end - axis_start
    lines = []
    for segment in segments:
        x1, y1, x2, y2 = segment
        if vertical and abs(x1 - x2) <= 3:
            coordinate, start, end = (x1 + x2) // 2, min(y1, y2), max(y1, y2)
            near_sides = (abs(coordinate - x) <= 20 or abs(coordinate - x - width) <= 20)
        elif not vertical and abs(y1 - y2) <= 3:
            coordinate, start, end = (y1 + y2) // 2, min(x1, x2), max(x1, x2)
            near_sides = (abs(coordinate - y) <= 20 or abs(coordinate - y - height) <= 20)
        else:
            continue
        if near_sides and end >= axis_start - 5 and start <= axis_end + 5:
            lines.append((coordinate, max(start, axis_start), min(end, axis_end)))

    clusters: list[list[tuple[int, int, int]]] = []
    for line in sorted(lines):
        if not clusters or line[0] - clusters[-1][-1][0] > 3:
            clusters.append([line])
        else:
            clusters[-1].append(line)

    qualified = []
    for cluster in clusters:
        intervals = sorted((start, end) for _, start, end in cluster)
        covered = 0
        if intervals:
            start, end = intervals[0]
            for next_start, next_end in intervals[1:]:
                if next_start > end:
                    covered += end - start
                    start, end = next_start, next_end
                else:
                    end = max(end, next_end)
            covered += end - start
        if covered >= 0.65 * span:
            coordinate = round(sum(line[0] for line in cluster) / len(cluster))
            qualified.append((coordinate, covered))

    result = []
    for side in (x, x + width) if vertical else (y, y + height):
        nearby = [line for line in qualified if abs(line[0] - side) <= 20]
        result.extend(line[0] for line in nearby)
    return list(dict.fromkeys(result))


def _near_container_border(
    segment: tuple[int, int, int, int],
    box: tuple[int, int, int, int],
    vertical_borders: list[int],
    horizontal_borders: list[int],
) -> bool:
    if not _near_border(segment, box, tolerance=20):
        return False
    x1, y1, x2, y2 = segment
    if abs(x1 - x2) <= 3:
        return any(abs((x1 + x2) // 2 - coordinate) <= 3 for coordinate in vertical_borders)
    if abs(y1 - y2) <= 3:
        return any(abs((y1 + y2) // 2 - coordinate) <= 3 for coordinate in horizontal_borders)
    return False


def _segments(image: np.ndarray, boxes: list[tuple[int, int, int, int]],
              containers: list[tuple[int, int, int, int]] | None = None) -> list[tuple[int, int, int, int]]:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 35, 110)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=25,
                            minLineLength=20, maxLineGap=5)
    if lines is None:
        return []
    segments: list[tuple[int, int, int, int]] = []
    for line in lines:
        x1, y1, x2, y2 = (int(value) for value in line[0])
        if abs(x1 - x2) <= 3:
            x1 = x2 = (x1 + x2) // 2
        elif abs(y1 - y2) <= 3:
            y1 = y2 = (y1 + y2) // 2
        else:
            continue
        segment = (x1, y1, x2, y2)
        segments.append(segment)
    container_borders = [
        (box, _container_border_coordinates(segments, box, True),
         _container_border_coordinates(segments, box, False))
        for box in containers or []
    ]
    return [
        segment for segment in segments
        if not any(_near_container_border(segment, box, vertical, horizontal)
                   for box, vertical, horizontal in container_borders)
        and not any(_near_border(segment, box) for box in boxes)
        and not any(_inside((segment[0], segment[1]), box)
                    and _inside((segment[2], segment[3]), box) for box in boxes)
    ]


def _connected(first: tuple[int, int, int, int], second: tuple[int, int, int, int]) -> bool:
    endpoints_a = [(first[0], first[1]), (first[2], first[3])]
    endpoints_b = [(second[0], second[1]), (second[2], second[3])]
    if min(math.dist(a, b) for a in endpoints_a for b in endpoints_b) <= 8:
        return True
    if first[1] == first[3] and second[1] == second[3]:
        return (abs(first[1] - second[1]) <= 4
                and max(min(first[0], first[2]), min(second[0], second[2]))
                <= min(max(first[0], first[2]), max(second[0], second[2])) + 8)
    if first[0] == first[2] and second[0] == second[2]:
        return (abs(first[0] - second[0]) <= 4
                and max(min(first[1], first[3]), min(second[1], second[3]))
                <= min(max(first[1], first[3]), max(second[1], second[3])) + 8)
    return False


def _connector_groups(segments: list[tuple[int, int, int, int]]) -> list[list[tuple[int, int, int, int]]]:
    remaining = set(range(len(segments)))
    groups = []
    while remaining:
        queue = [remaining.pop()]
        indexes = []
        while queue:
            current = queue.pop()
            indexes.append(current)
            matches = [other for other in remaining if _connected(segments[current], segments[other])]
            for other in matches:
                remaining.remove(other)
                queue.append(other)
        groups.append([segments[index] for index in indexes])
    return groups


def _route(group: list[tuple[int, int, int, int]], source_box: tuple[int, int, int, int],
           target_box: tuple[int, int, int, int]) -> list[tuple[float, float]]:
    def endpoints(segment: tuple[int, int, int, int]) -> list[tuple[int, int]]:
        return [(segment[0], segment[1]), (segment[2], segment[3])]

    start = min(range(len(group)), key=lambda i: min(_distance_to_border(p, source_box) for p in endpoints(group[i])))
    end = min(range(len(group)), key=lambda i: min(_distance_to_border(p, target_box) for p in endpoints(group[i])))
    previous: dict[int, int | None] = {start: None}
    queue = deque([start])
    while queue and end not in previous:
        current = queue.popleft()
        for index in range(len(group)):
            if index not in previous and _connected(group[current], group[index]):
                previous[index] = current
                queue.append(index)
    if end not in previous:
        return []
    route = []
    current: int | None = end
    while current is not None:
        route.append(current)
        current = previous[current]
    route.reverse()
    points = []
    for left, right in zip(route, route[1:]):
        first, second = group[left], group[right]
        if (first[0] == first[2]) == (second[0] == second[2]):
            continue
        a, b = min(((a, b) for a in endpoints(first) for b in endpoints(second)),
                   key=lambda pair: math.dist(pair[0], pair[1]))
        points.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
    return points


def _classify_arrow(dark: np.ndarray, point: tuple[int, int],
                    direction: tuple[float, float]) -> str | None:
    x, y = point
    if abs(direction[0]) >= abs(direction[1]):
        sign = 1 if direction[0] >= 0 else -1
        rows = [[
            dark[y + offset, x + sign * distance]
            for offset in range(-10, 11)
            if abs(offset) > 1 and 2 * abs(offset) <= distance * 1.1
            and 0 <= y + offset < dark.shape[0]
            and 0 <= x + sign * distance < dark.shape[1]
        ] for distance in range(2, 19)]
    else:
        sign = 1 if direction[1] >= 0 else -1
        rows = [[
            dark[y + sign * distance, x + offset]
            for offset in range(-10, 11)
            if abs(offset) > 1 and 2 * abs(offset) <= distance * 1.1
            and 0 <= y + sign * distance < dark.shape[0]
            and 0 <= x + offset < dark.shape[1]
        ] for distance in range(2, 19)]
    last_active = max((index for index, row in enumerate(rows) if any(row)), default=-1)
    samples = [pixel for row in rows[:last_active + 1] for pixel in row]
    if not samples:
        return None
    fill_ratio = sum(samples) / len(samples)
    center_samples = [
        dark[y, x + sign * distance] if abs(direction[0]) >= abs(direction[1])
        else dark[y + sign * distance, x]
        for distance in range(3, 9)
        if (0 <= x + sign * distance < dark.shape[1]
            if abs(direction[0]) >= abs(direction[1])
            else 0 <= y + sign * distance < dark.shape[0])
    ]
    if (center_samples and sum(center_samples) / len(center_samples) >= 0.65
            and fill_ratio >= 0.4):
        return "closed"
    if fill_ratio >= 0.35:
        return "open"
    return None


def _arrow_at(image: np.ndarray, point: tuple[int, int],
              direction: tuple[float, float] = (-1, 0)) -> str | None:
    """Classify a local open/filled arrowhead candidate; all results need review."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return _classify_arrow(gray < 160, point, direction)


def _border_direction(point: tuple[int, int],
                      box: tuple[int, int, int, int]) -> tuple[float, float]:
    x, y = point
    bx, by, width, height = box
    side = min(
        ((abs(x - bx), (-1.0, 0.0)), (abs(x - bx - width), (1.0, 0.0)),
         (abs(y - by), (0.0, -1.0)), (abs(y - by - height), (0.0, 1.0))),
        key=lambda item: item[0],
    )
    return side[1]


def _nearest_border(point: tuple[int, int],
                    box: tuple[int, int, int, int]) -> tuple[int, int]:
    x, y = point
    bx, by, width, height = box
    if bx <= x <= bx + width and by <= y <= by + height:
        return min(
            ((bx, y), (bx + width, y), (x, by), (x, by + height)),
            key=lambda border: math.dist(point, border),
        )
    return min(max(x, bx), bx + width), min(max(y, by), by + height)


def _arrow_at_border(image: np.ndarray, point: tuple[int, int],
                     box: tuple[int, int, int, int]) -> str | None:
    direction = _border_direction(point, box)
    found = set()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    dark = gray < 140
    tangent = (0, 1) if abs(direction[0]) >= abs(direction[1]) else (1, 0)
    for distance in range(9):
        for offset in range(-6, 7):
            probe = (
                round(point[0] + direction[0] * distance + tangent[0] * offset),
                round(point[1] + direction[1] * distance + tangent[1] * offset),
            )
            classification = _classify_arrow(dark, probe, direction)
            if classification:
                found.add(classification)
    if "closed" in found:
        return "closed"
    if "open" in found:
        return "open"
    return None


def _arrow_at_endpoints(image: np.ndarray, points: list[tuple[int, int]],
                        box: tuple[int, int, int, int]) -> str | None:
    if not points:
        return None
    distances = {point: _distance_to_border(point, box) for point in set(points)}
    closest = min(distances.values())
    classifications = {
        _arrow_at_border(image, _nearest_border(point, box), box)
        for point, distance in distances.items()
        if distance <= closest + 3
    }
    if "closed" in classifications:
        return "closed"
    if "open" in classifications:
        return "open"
    return None


def read_image(path: Path, *, ocr: bool = True, language: str = "eng",
               tesseract: str | None = None) -> Diagram:
    if not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")
    executable = None
    if ocr:
        executable = shutil.which(tesseract or "tesseract")
        if executable is None:
            raise RuntimeError("Tesseract is unavailable; install it or explicitly request geometry-only mode.")
    data = np.fromfile(str(path), dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Could not decode image: {path}")
    if image.shape[0] * image.shape[1] > 20_000_000:
        raise ValueError("Image exceeds the 20 megapixel processing limit.")
    boxes = _rectangles(image)
    if not boxes:
        raise ValueError("No candidate boxes found; use an editable source or review the image.")
    backgrounds = _background_containers(image, boxes)
    boxes = [box for box in boxes
             if not any(_box_iou(box, background) >= 0.9 for background in backgrounds)]
    boxes.extend(backgrounds)
    boxes.sort(key=lambda box: (box[1], box[0], -box[2] * box[3]))
    if len(boxes) > 500:
        raise ValueError("Image contains more than 500 candidate boxes; split it into smaller views.")
    diagram = Diagram(name=path.stem, source_format="image")
    diagram.warnings.extend([
        "Los elementos y relaciones de la imagen son candidatos que requieren revisión.",
        "Cobertura desconocida: no se proporcionó un inventario de referencia.",
        "Las flechas y su dirección se estiman geométricamente y deben verificarse.",
    ])
    if not ocr:
        diagram.warnings.append("OCR desactivado: las etiquetas están pendientes de revisión.")
    parents: dict[int, int] = {}
    for index, box in enumerate(boxes):
        containing = [i for i, candidate in enumerate(boxes) if _contained(box, candidate)]
        if containing:
            parents[index] = min(containing, key=lambda i: boxes[i][2] * boxes[i][3])
    for index, (x, y, width, height) in enumerate(boxes):
        parent = parents.get(index)
        relative_x, relative_y = x, y
        if parent is not None:
            relative_x -= boxes[parent][0]
            relative_y -= boxes[parent][1]
        is_container = index in parents.values()
        label = f"[Por definir: elemento {index + 1}]"
        if executable is not None:
            crop_height = min(height, 40) if is_container else height
            crop = image[y:y + crop_height, x:x + width]
            text = _ocr(crop, language, executable)
            if text:
                label = text
            else:
                diagram.warnings.append(f"Sin texto OCR para el elemento {index + 1}.")
        diagram.nodes.append(Node(f"image-node-{index}", label, relative_x, relative_y,
                                  width, height, parent=f"image-node-{parent}" if parent is not None else None,
                                  kind="container" if is_container else "component"))
    leaf_indexes = [index for index in range(len(boxes)) if index not in parents.values()]
    container_indexes = set(parents.values())
    segments = _segments(
        image, [boxes[index] for index in leaf_indexes],
        [boxes[index] for index in container_indexes],
    )
    if len(segments) > 3000:
        raise ValueError("Image contains more than 3000 candidate line segments; split it into smaller views.")
    groups = _connector_groups(segments)
    unresolved = 0
    candidates: dict[tuple[int, int], tuple[float, list[tuple[int, int, int, int]]]] = {}
    for group in groups:
        endpoints = [(segment[0], segment[1]) for segment in group]
        endpoints.extend((segment[2], segment[3]) for segment in group)
        touching = {index for index in leaf_indexes
                    if min(_distance_to_border(point, boxes[index]) for point in endpoints) <= 40}
        if len(touching) != 2:
            if len(touching) < 3:
                unresolved += 1
                continue
            group_center = (
                (min(point[0] for point in endpoints) + max(point[0] for point in endpoints)) / 2,
                (min(point[1] for point in endpoints) + max(point[1] for point in endpoints)) / 2,
            )
            hub = min(touching, key=lambda index: math.dist(
                (boxes[index][0] + boxes[index][2] / 2,
                 boxes[index][1] + boxes[index][3] / 2), group_center
            ))
            pairs = [(hub, index) for index in touching if index != hub]
        else:
            pairs = [tuple(sorted(touching))]
        for first, second in pairs:
            first, second = sorted((first, second))
            endpoint_score = sum(
                min(_distance_to_border(point, boxes[index]) for point in endpoints)
                for index in (first, second)
            )
            current = candidates.get((first, second))
            if current is None or endpoint_score < current[0]:
                candidates[(first, second)] = (endpoint_score, group)

    for (first, second), (_, group) in sorted(candidates.items()):
        endpoints = [(segment[0], segment[1]) for segment in group]
        endpoints.extend((segment[2], segment[3]) for segment in group)
        first_endpoint_set = [point for point in endpoints
                              if _distance_to_border(point, boxes[first]) <= 40]
        second_endpoint_set = [point for point in endpoints
                               if _distance_to_border(point, boxes[second]) <= 40]
        first_arrow = _arrow_at_endpoints(image, first_endpoint_set, boxes[first])
        second_arrow = _arrow_at_endpoints(image, second_endpoint_set, boxes[second])
        if (first_arrow and not second_arrow) or (first_arrow == "closed" and second_arrow == "open"):
            first, second = second, first
            first_arrow, second_arrow = second_arrow, first_arrow
        style = "edgeStyle=orthogonalEdgeStyle;"
        if second_arrow and (not first_arrow or second_arrow == "closed"):
            style += f"endArrow={'open' if second_arrow == 'open' else 'block'};"
        else:
            style += "endArrow=none;"
        diagram.edges.append(Edge(
            id=f"image-edge-{len(diagram.edges)}", source=f"image-node-{first}",
            target=f"image-node-{second}", label="[Pendiente de validación]",
            points=_route(group, boxes[first], boxes[second]), style=style, proposed=True,
            kind=f"arrow-{second_arrow}" if second_arrow and not first_arrow else "",
        ))
    if unresolved:
        diagram.warnings.append(f"{unresolved} grupos de segmentos no pudieron asociarse a dos elementos.")
    diagram.validate()
    return diagram
