import asyncio
from logging import exception
import threading
import os
import edge_tts # pip install edge-tts
import pygame # pip install pygame

VOICE = "zh-CN-YunyeNeural"
BUFFERSIZE = 1024

def remove_file(file_path):
    max_attempts = 3
    attempst = 0
    while attempst < max_attempts:
        try:
            with open(file_path, "wb"):
                pass
            os.remove(file_path)
            break
        except exception as e:
            print(f"error : {e}")
            attempst += 1

async def amain(TEXT, output_file) -> None:
    try:
        cm_txt = edge_tts.Communicate(TEXT, VOICE)
        await cm_txt.save(output_file)
        print(f"[TTS] File saved as {output_file}")
        thread = threading.Thread(target=play_audio, args=(output_file,))
        thread.start()
        thread.join()
    except Exception as e:
        print(f"error : {e}")
    finally:
        remove_file(output_file)

def play_audio(file_path):
    try:
        pygame.init()
        pygame.mixer.init()
        print(f"[AUDIO] Playing audio from {file_path}")
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
         pygame.time.Clock().tick(10)
        pygame.quit()

    except Exception as e:
        print(f"error : {e}")


def speak(TEXT, output_file=None):
    if output_file is None:
        output_file = f"{os.getcwd()}/speech.mp3"
        asyncio.run(amain(TEXT, output_file))

speak("this AI is built by Sanskar mishra")
