import multiprocessing
import uvicorn
from backend import api
from gui import App

def start_api():
    uvicorn.run(api, host="127.0.0.1", port=8000)

def start_gui():
    App().mainloop()

if __name__ == "__main__":
    multiprocessing.Process(target=start_api).start()
    start_gui()
