class Frame:
    def __init__(self):
        self.rolls = []

    def add_roll(self, pins):
        self.rolls.append(pins)

    def is_strike(self):
        return len(self.rolls) > 0 and self.rolls[0] == 10

    def is_spare(self):
        return len(self.rolls) >= 2 and sum(self.rolls[:2]) == 10

    def get_score(self, next_frame=None, second_next_frame=None):
        # Базовые очки
        if len(self.rolls) <= 2:
            frame_score = sum(self.rolls)
        else:
            frame_score = sum(self.rolls)

        # Добавляем бонусы за страйк
        if self.is_strike() and next_frame and len(next_frame.rolls) > 0:
            frame_score += next_frame.rolls[0]
            if len(next_frame.rolls) > 1:
                frame_score += next_frame.rolls[1]
            elif next_frame.is_strike() and second_next_frame and len(second_next_frame.rolls) > 0:
                frame_score += second_next_frame.rolls[0]

        # Добавляем бонусы за спэр
        elif self.is_spare() and next_frame and len(next_frame.rolls) > 0:
            frame_score += next_frame.rolls[0]

        # Добавляем третий бросок для 10-го фрейма
        if len(self.rolls) == 3:
            frame_score += self.rolls[2]

        return frame_score
