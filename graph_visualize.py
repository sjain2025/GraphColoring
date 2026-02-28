"""
US map graph coloring: 4-color the entire US (all states), no two adjacent states same color.
Run: python graph_visualize.py
"""

from typing import List, Dict, Optional

try:
    import geopandas as gpd
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
except ImportError:
    print("Install dependencies: pip install geopandas matplotlib")
    raise


# GeoJSON "name" -> state abbreviation (for all states in the map)
NAME_TO_ABBREV = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR",
    "California": "CA", "Colorado": "CO", "Connecticut": "CT",
    "Delaware": "DE", "District of Columbia": "DC", "Florida": "FL",
    "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL",
    "Indiana": "IN", "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY",
    "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
    "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN",
    "Mississippi": "MS", "Missouri": "MO", "Montana": "MT",
    "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH",
    "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY",
    "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH",
    "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA",
    "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD",
    "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
    "Virginia": "VA", "Washington": "WA", "West Virginia": "WV",
    "Wisconsin": "WI", "Wyoming": "WY", "Puerto Rico": "PR",
}

# Adjacency: each state (abbrev) -> list of neighboring state abbrevs (borders only).
# Based on standard US state border lists. AK and HI have no land borders.
STATE_NEIGHBORS: Dict[str, List[str]] = {
    "AL": ["FL", "GA", "MS", "TN"],
    "AZ": ["CA", "CO", "NM", "NV", "UT"],
    "AR": ["LA", "MS", "MO", "OK", "TN", "TX"],
    "CA": ["AZ", "NV", "OR"],
    "CO": ["KS", "NE", "NM", "OK", "UT", "WY"],
    "CT": ["MA", "NY", "RI"],
    "DE": ["MD", "NJ", "PA"],
    "DC": ["MD", "VA"],
    "FL": ["AL", "GA"],
    "GA": ["AL", "FL", "NC", "SC", "TN"],
    "ID": ["MT", "NV", "OR", "UT", "WA", "WY"],
    "IL": ["IN", "IA", "KY", "MO", "WI"],
    "IN": ["IL", "KY", "MI", "OH"],
    "IA": ["IL", "MN", "MO", "NE", "SD", "WI"],
    "KS": ["CO", "MO", "NE", "OK"],
    "KY": ["IL", "IN", "MO", "OH", "TN", "VA", "WV"],
    "LA": ["AR", "MS", "TX"],
    "ME": ["NH"],
    "MD": ["DE", "PA", "VA", "WV", "DC"],
    "MA": ["CT", "NH", "NY", "RI", "VT"],
    "MI": ["IN", "OH", "WI"],
    "MN": ["IA", "ND", "SD", "WI"],
    "MS": ["AL", "AR", "LA", "TN"],
    "MO": ["AR", "IA", "IL", "KS", "KY", "NE", "OK", "TN"],
    "MT": ["ID", "ND", "SD", "WY"],
    "NE": ["CO", "IA", "KS", "MO", "SD", "WY"],
    "NV": ["AZ", "CA", "ID", "OR", "UT"],
    "NH": ["ME", "MA", "VT"],
    "NJ": ["DE", "NY", "PA"],
    "NM": ["AZ", "CO", "OK", "TX", "UT"],
    "NY": ["CT", "MA", "NJ", "PA", "RI", "VT"],
    "NC": ["GA", "SC", "TN", "VA"],
    "ND": ["MN", "MT", "SD"],
    "OH": ["IN", "KY", "MI", "PA", "WV"],
    "OK": ["AR", "CO", "KS", "MO", "NM", "TX"],
    "OR": ["CA", "ID", "NV", "WA"],
    "PA": ["DE", "MD", "NJ", "NY", "OH", "WV"],
    "RI": ["CT", "MA", "NY"],
    "SC": ["GA", "NC"],
    "SD": ["IA", "MN", "MT", "NE", "ND", "WY"],
    "TN": ["AL", "AR", "GA", "KY", "MS", "MO", "NC", "VA"],
    "TX": ["AR", "LA", "NM", "OK"],
    "UT": ["AZ", "CO", "ID", "NM", "NV", "WY"],
    "VA": ["KY", "MD", "NC", "TN", "WV", "DC"],
    "VT": ["MA", "NH", "NY"],
    "WA": ["ID", "OR"],
    "WV": ["KY", "MD", "OH", "PA", "VA"],
    "WI": ["IL", "IA", "MI", "MN"],
    "WY": ["CO", "ID", "MT", "NE", "SD", "UT"],
    "AK": [],   # no shared land borders with other US states
    "HI": [],   # no shared land borders
    "PR": [],   # territory, no US state borders
}

# Color name -> hex for map
COLOR_MAP = {
    "Red": "#e74c3c",
    "Green": "#2ecc71",
    "Blue": "#3498db",
    "Yellow": "#f1c40f",
}

US_STATES_GEOJSON_URL = (
    "https://raw.githubusercontent.com/PublicaMundi/MappingAPI/master/data/geojson/us-states.json"
)


class Node:
    def __init__(self, name: str):
        self.name = name
        self.neighbors: List["Node"] = []
        self.color: Optional[str] = None

    def add_neighbor(self, node: "Node"):
        if node not in self.neighbors:
            self.neighbors.append(node)
            node.neighbors.append(self)


class Graph:
    def __init__(self):
        self.nodes: Dict[str, Node] = {}

    def add_node(self, name: str):
        if name not in self.nodes:
            self.nodes[name] = Node(name)

    def add_edge(self, a: str, b: str):
        self.add_node(a)
        self.add_node(b)
        self.nodes[a].add_neighbor(self.nodes[b])

    def is_valid_color(self, node: Node, color: str) -> bool:
        for neighbor in node.neighbors:
            if neighbor.color == color:
                return False
        return True

    def select_unassigned_node(self) -> Optional[Node]:
        unassigned = [n for n in self.nodes.values() if n.color is None]
        if not unassigned:
            return None
        return min(unassigned, key=lambda n: len(n.neighbors))

    def backtrack(self, colors: List[str]) -> bool:
        node = self.select_unassigned_node()
        if node is None:
            return True
        for color in colors:
            if self.is_valid_color(node, color):
                node.color = color
                if self.backtrack(colors):
                    return True
                node.color = None
        return False

    def solve(self, colors: List[str]) -> bool:
        return self.backtrack(colors)


def build_full_us_graph() -> Graph:
    """Build graph of all US states with edges = shared border."""
    g = Graph()
    for state in STATE_NEIGHBORS:
        g.add_node(state)
    for state, neighbors in STATE_NEIGHBORS.items():
        for nb in neighbors:
            if state < nb:  # add each edge once
                g.add_edge(state, nb)
    return g


def visualize_on_us_map(graph: Graph):
    """Load real US state boundaries and color every state by the solution."""
    gdf = gpd.read_file(US_STATES_GEOJSON_URL)

    fill_colors = []
    for _, row in gdf.iterrows():
        name = row.get("name", "")
        abbrev = NAME_TO_ABBREV.get(name)
        if abbrev and abbrev in graph.nodes and graph.nodes[abbrev].color:
            fill_colors.append(COLOR_MAP.get(graph.nodes[abbrev].color, "#cccccc"))
        else:
            fill_colors.append("#e8e8e8")

    gdf["fill_color"] = fill_colors

    fig, ax = plt.subplots(1, 1, figsize=(14, 9))
    gdf.boundary.plot(ax=ax, linewidth=0.4, color="gray")
    gdf.plot(ax=ax, color=gdf["fill_color"], edgecolor="gray", linewidth=0.5)

    legend_handles = [
        Patch(facecolor=COLOR_MAP[c], edgecolor="gray", label=c)
        for c in ["Red", "Green", "Blue", "Yellow"]
    ]
    ax.legend(handles=legend_handles, loc="lower left", fontsize=10)
    ax.set_title("US Map – 4-Coloring (no two adjacent states share a color)")
    ax.axis("off")
    plt.tight_layout()
    plt.savefig("graph_coloring.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.show()


if __name__ == "__main__":
    graph = build_full_us_graph()
    colors = ["Red", "Green", "Blue", "Yellow"]

    if graph.solve(colors):
        for name in sorted(graph.nodes.keys()):
            node = graph.nodes[name]
            print(f"{name}: {node.color}")
        visualize_on_us_map(graph)
    else:
        print("No solution found")
