import pyautogui
import time
from datetime import datetime

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

print("step 1 : open chrome browser and open a new tab")
pyautogui.hotkey('win', 'r')
time.sleep(1)  
pyautogui.write('chrome')
time.sleep(1)
pyautogui.press('enter')
time.sleep(2)
pyautogui.hotkey('ctrl', 't')
time.sleep(1)

print("step 2 : load Groww site")
pyautogui.write('https://news.google.com/')
pyautogui.press('enter')  
time.sleep(2)  
 # Scroll down to make the desired content visible
print("step 3 : copy the data from the site and close the window")
pyautogui.moveTo(500, 400, duration=1)
time.sleep(1)
pyautogui.click(clicks=3, interval=0.2)
time.sleep(1)

pyautogui.hotkey('ctrl', 'c')
time.sleep(1)
pyautogui.hotkey('ctrl', 'w')
time.sleep(1)

print ("step 4 : open the excel")
pyautogui.hotkey('win', 'r')
time.sleep(1)
pyautogui.write('excel')
time.sleep(1)
pyautogui.press('enter')
time.sleep(2)

print("step 5 : paste the data in the excel and save the file")
pyautogui.press('enter')
time.sleep(1)
currentDateTime=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
currentDate=datetime.now().strftime("%Y-%m-%d")
pyautogui.write(currentDateTime)
pyautogui.press('tab')
time.sleep(1)
pyautogui.hotkey('ctrl', 'v')
pyautogui.press('tab')
time.sleep(1) 
pyautogui.write('Current affairs : news from Google News')
pyautogui.screenshot().save('daily_report_screenshot.png')
time.sleep(1)
pyautogui.hotkey('ctrl', 's')
time.sleep(1)
pyautogui.write('daily_report_' + currentDate)
pyautogui.press('enter')