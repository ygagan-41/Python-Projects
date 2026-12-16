import pygame
import time

CLEAR = "\033[2J"
CLEAR_AND_RETURN = "\033[H"

def alarm(seconds):
    time_elapsed = 0

    print(CLEAR)
    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed +=1

        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60 

        print(f"{CLEAR_AND_RETURN} ALARM WILL SOUND IN {minutes_left:02d}:{seconds_left:02d}")

    pygame.mixer.init()
    pygame.mixer.music.load("alarm.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(1)



minutes = int(input("how many minutes to wait: "))
seconds = int(input("how many seconds to wait: "))
total_seconds = minutes * 60 + seconds
alarm(total_seconds)