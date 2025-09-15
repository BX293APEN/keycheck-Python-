from pynput import keyboard
from time import sleep
import subprocess, pyautogui, json, os

class KeyLogger(keyboard.Listener):
    def __init__(self, configFile):
        self.configFile = configFile
        self.setup(True)
        super().__init__(on_press = self.on_press,on_release = self.on_release)
    
    def __enter__(self):
        self.start()
        return self
    
    def __exit__(self, *args):
        self.stop()
        
    def setup(self, reload = False):
        if reload:
            with open(self.configFile, "r", encoding="UTF-8") as f:
                self.config = json.loads(f.read())
        self.keyList = []

    def on_press(self, key):
        if str(key) == '"\'"':
            self.keyList.append("Key.sq")
        else:
            self.keyList.append(str(key).replace("'", ""))
    
    def on_release(self, key):
        self.check_shortcut()
        self.setup((key == keyboard.Key.esc))
    
    def exec_cmd(self, command):
        subprocess.Popen(command, shell=True)

    def check_shortcut(self):
        for sc, command in self.config["shortcut"].items():
            if set(self.keyList) == set(sc.split(",")):
                if command in self.config["user"].keys():
                    exec(self.config["user"][command])
                else:
                    self.exec_cmd(command)
                return


if __name__ == "__main__":
    dirName = os.path.dirname(os.path.abspath(__file__))
    with KeyLogger(f"{dirName}/config.json") as keyLogger:
        keyLogger.join()

