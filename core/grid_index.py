"""A uniform grid over boxes (x1, y1, x2, y2): a prefilter for the box
searches of insert_vias and the via table (core/vias.py compute), which
otherwise test every box against every other.

query(box) returns the positions of the boxes added that may touch box, in
the order they were added; the caller still makes its own exact test
(vias._overlap, auto_via._box, _inside), so the result is the one a scan of
every box in order gives. A box is kept in every cell its closed extent
touches, so two boxes that share any point share a cell. A box that would
take more than MAX_CELLS cells is kept apart and returned by every query.
"""

from math import floor

MAX_CELLS = 4096


class GridIndex:
    def __init__(self, cell):
        self.cell = float(cell)
        self.cells = {}                  # (i, j) -> [position]
        self.wide = []                   # positions of boxes too large for the cells
        self.boxes = []                  # position -> (box, item)

    def __len__(self):
        return len(self.boxes)

    def _span(self, box):
        c = self.cell
        return floor(box[0] / c), floor(box[1] / c), floor(box[2] / c), floor(box[3] / c)

    def add(self, box, item=None):
        """Keep box (and item) at the next position; returns the position."""
        k = len(self.boxes)
        self.boxes.append((box, item))
        i1, j1, i2, j2 = self._span(box)
        if (i2 - i1 + 1) * (j2 - j1 + 1) > MAX_CELLS:
            self.wide.append(k)
            return k
        cells = self.cells
        for i in range(i1, i2 + 1):
            for j in range(j1, j2 + 1):
                cells.setdefault((i, j), []).append(k)
        return k

    def query(self, box):
        """The positions of the boxes that may touch box, ascending."""
        i1, j1, i2, j2 = self._span(box)
        found = set(self.wide)
        cells = self.cells
        if (i2 - i1 + 1) * (j2 - j1 + 1) > MAX_CELLS:
            # A huge query: go through the cells kept instead of the cells it spans.
            for (i, j), ks in cells.items():
                if i1 <= i <= i2 and j1 <= j <= j2:
                    found.update(ks)
        else:
            for i in range(i1, i2 + 1):
                for j in range(j1, j2 + 1):
                    ks = cells.get((i, j))
                    if ks:
                        found.update(ks)
        return sorted(found)

    def items(self, box):
        """(box, item) of the boxes that may touch box, in the order added."""
        boxes = self.boxes
        return [boxes[k] for k in self.query(box)]
