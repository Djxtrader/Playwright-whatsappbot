import pyautogui
pyautogui.FAILSAFE = True  # Enable fail-safe feature
pyautogui.PAUSE = 4  # Set pause between actions
pyautogui.alert("This script will start in 5 seconds. Move your mouse to the top-left corner to abort.")
pyautogui.sleep(5)  # Wait for 5 seconds before starting