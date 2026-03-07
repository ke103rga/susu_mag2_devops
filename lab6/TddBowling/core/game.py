from .frame import Frame


class Game:
    def __init__(self):
        self.frames = [Frame()]
        self.current_frame = 0

    def add(self, pins):
        current = self.frames[self.current_frame]
        current.add_roll(pins)

        # Проверяем, нужно ли перейти к следующему фрейму
        if self._should_advance():
            if self.current_frame < 9:  # Ещё не 10-й фрейм
                self.frames.append(Frame())
                self.current_frame += 1
            elif self.current_frame == 9 and len(self.frames) < 11:  # 10-й фрейм, нужны бонусные
                # Создаём бонусные фреймы только если они реально нужны
                if (current.is_strike() and len(current.rolls) < 3) or \
                        (current.is_spare() and len(current.rolls) == 2):
                    self.frames.append(Frame())
                    self.current_frame += 1

    def _should_advance(self):
        """Проверяет, нужно ли перейти к следующему фрейму"""
        frame = self.frames[self.current_frame]

        if self.current_frame < 9:  # Фреймы 1-9
            return frame.is_strike() or len(frame.rolls) == 2
        else:  # 10-й фрейм
            if len(frame.rolls) == 1:
                return False  # Всегда ждём второй бросок
            elif len(frame.rolls) == 2:
                # Если это не страйк и не спэр - фрейм завершён
                if not frame.is_strike() and sum(frame.rolls) < 10:
                    return True
                # Если страйк или спэр - ждём третий бросок
                return False
            elif len(frame.rolls) == 3:
                return True  # Три броска - фрейм завершён
        return False

    def get_current_frame(self):
        return min(self.current_frame + 1, 10)

    def get_score(self):
        total = 0
        # Считаем только для первых 10 фреймов
        for i in range(min(len(self.frames), 10)):
            # Получаем следующие фреймы только если они существуют и имеют броски
            next_frame = None
            second_next = None

            if i + 1 < len(self.frames):
                # Проверяем, что в следующем фрейме есть хотя бы один бросок
                if len(self.frames[i + 1].rolls) > 0:
                    next_frame = self.frames[i + 1]

            if i + 2 < len(self.frames):
                # Проверяем, что во втором следующем фрейме есть хотя бы один бросок
                if len(self.frames[i + 2].rolls) > 0:
                    second_next = self.frames[i + 2]

            total += self.frames[i].get_score(next_frame, second_next)
        return total

    def get_score_for_frame(self, frame_number):
        if frame_number > 10:
            frame_number = 10

        total = 0
        for i in range(frame_number):
            next_frame = None
            second_next = None

            if i + 1 < len(self.frames) and len(self.frames[i + 1].rolls) > 0:
                next_frame = self.frames[i + 1]

            if i + 2 < len(self.frames) and len(self.frames[i + 2].rolls) > 0:
                second_next = self.frames[i + 2]

            total += self.frames[i].get_score(next_frame, second_next)
        return total