from typing import Tuple

import numpy as np

# Tile graphics structured type compatible with Console.tiles_rgb.
graphic_dt = np.dtype(
    [
        ("ch", np.int32), # Unicode codepoint.
        ("fg", "3B"), # 3 unsigned bytes for RB colors
        ("bg", "3B"),
    ]
)

# Title struct used for statically defined tile data
tile_dt = np.dtype(
    [
        ("walkable", np.bool),
        ("transparent", np.bool), # True if this doesn't block FOV
        ("dark", graphic_dt), # Not in the FOV
        ("light", graphic_dt), # In the FOV
    ]
)

def new_tile(
        *, # Enforces the use of eywords so paramter order isn't fixed
        walkable: int,
        transparent: int,
        dark: Tuple[int, Tuple[int,int,int],Tuple[int,int,int]],
        light: Tuple[int, Tuple,[int,int,int], Tuple[int,int,int]],
    ) -> np.ndarray:
    return np.array((walkable, transparent, dark, light), dtype=tile_dt)

# SHROUD represents unexplored/unseen tiles
SHROUD = np.array((ord(" "), (255,255,255), (0,0,0)), dtype=graphic_dt)

floor = new_tile(
        walkable=True,
        transparent=True,
        dark=(ord("."), (255,255,255), (50,50,150)),
        light=(ord("."), (255,255,255), (200,180,50)),
        )
wall = new_tile(
        walkable=False,
        transparent=False,
        dark=(ord("#"),(255,255,255), (0,0,100)),
        light=(ord("#"),(255,255,255),(0,0,50)),
        )
down_stairs = new_tile(
        walkable=True,
        transparent=True,
        dark=(ord(">"), (0, 0, 100), (50, 50, 150)),
        light=(ord(">"), (255, 255, 255), (200, 180, 50)),
        )
