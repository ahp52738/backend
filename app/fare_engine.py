from typing import Dict

class FareEngine:
    """Configuration-driven fare engine.
    The fare matrix is a nested dict[str][str] -> int, e.g. matrix['1']['2']=55.
    Symmetry is recommended but not required.
    """
    def __init__(self, matrix: Dict[str, Dict[str, int]]):
        self.matrix = matrix

    def available_zones(self):
        # Return sorted list of unique zones from keys
        zones = set(self.matrix.keys())
        for z1, row in self.matrix.items():
            zones.update(row.keys())
        return sorted(int(z) for z in zones)

    def get_fare(self, from_zone: int, to_zone: int) -> int:
        fz, tz = str(from_zone), str(to_zone)
        # Try direct mapping
        if fz in self.matrix and tz in self.matrix[fz]:
            return int(self.matrix[fz][tz])
        # Try symmetric mapping
        if tz in self.matrix and fz in self.matrix[tz]:
            return int(self.matrix[tz][fz])
        # If not found, raise a descriptive error to signal missing config
        raise KeyError(f"No fare configured for zones {from_zone} -> {to_zone}. "
                       "Update fare_matrix.json to include this route.")
