class CheatMode:

    def __init__(self) -> None:
        self.infinite_lives = False
        self.invincible = False
        self.skip_used = False
    
    def handle_key(self, key: str) -> bool:
        if key == "i":
            self.infinite_lives = not self.infinite_lives
        elif key == "v":
            self.invincible = not self.invincible
        elif key == "k":
            self.skip_used = True
            return True
        return False
    
