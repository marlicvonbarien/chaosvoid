from typing import Optional

import tcod.event

from actions import Action, EscapeAction, BumpAction

class EventHandler(tcod.event.EventDispatch[Action]):
    def ev_quit(self, event: tcod.event.Quit) -> Optional[Action]:
        raise SystemExit()

    def ev_keydown(self, event: tcod.event.KeyDown) -> Optional[Action]:
        action: Optional[Action] = None

        key = event.sym

        if key == tcod.event.K_K:
            action = BumpAction(dx=0, dy=-1)
        elif key == tcod.event.K_J:
            action = BumpAction(dx=0, dy=1)
        elif key == tcod.event.K_H:
            action = BumpAction(dx=-1, dy=0)
        elif key == tcod.event.K_L:
            action = BumpAction(dx=1, dy=0)

        elif key == tcod.event.K_ESCAPE:
            action = EscapeAction()

        return action
