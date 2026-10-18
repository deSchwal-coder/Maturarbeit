import konstante
import pygame

class Text:
    def __init__(self, font, groesse, farbe, pos, inhalt):
        self.font = pygame.font.Font(font, groesse)
        self.inhalt = inhalt
        self.farbe = farbe
        self.text_rect = self.text.get_rect()
        self.text_rect.center = pos
    
    @property
    def text(self):
        return self.font.render(self.inhalt, False, self.farbe)
    
    def draw(self, display):
        display.blit(self.text, self.text_rect)
    
    def update(self, inhalt_neu):
        self.inhalt = inhalt_neu
