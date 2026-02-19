import pyautogui
import numpy as np
import time

class DesktopController:
    def __init__(self):
        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0
        self.screenWidth, self.screenHeight = pyautogui.size()
        self.screenWidth, self.screenHeight = pyautogui.size()
        self.frameR = 150
        self.smoothening = 7
        
        self.last_click_time = 0
        self.click_cooldown = 1.5
        self.plocX, self.plocY = 0, 0
        self.clocX, self.clocY = 0, 0

    def move_mouse(self, x, y, img_w, img_h):
        x1 = np.interp(x, (self.frameR, img_w - self.frameR), (0, self.screenWidth))
        y1 = np.interp(y, (self.frameR, img_h - self.frameR), (0, self.screenHeight))
        self.clocX = self.plocX + (x1 - self.plocX) / self.smoothening
        self.clocY = self.plocY + (y1 - self.plocY) / self.smoothening
        
        try:
            pyautogui.moveTo(self.screenWidth - self.clocX, self.clocY)
        except pyautogui.FailSafeException:
            pass

        self.plocX, self.plocY = self.clocX, self.clocY

    def left_click(self):
        if time.time() - self.last_click_time > self.click_cooldown:
            pyautogui.click()
            self.last_click_time = time.time()

    def right_click(self):
        if time.time() - self.last_click_time > self.click_cooldown:
            pyautogui.rightClick()
            self.last_click_time = time.time()

    def double_click(self):
        if time.time() - self.last_click_time > self.click_cooldown:
            pyautogui.doubleClick()
            self.last_click_time = time.time()

    def scroll_relative(self, dx, dy):
        sensitivity_divisor = 5 
        threshold = 10
        
        if abs(dy) > threshold:
            pyautogui.scroll(int(-dy / sensitivity_divisor))

        if abs(dx) > threshold:
            pyautogui.hscroll(int(dx / sensitivity_divisor))

    def volume_up(self):
        pyautogui.press("volumeup")

    def volume_down(self):
        pyautogui.press("volumedown")
