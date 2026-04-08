import os
import socket

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import uvicorn

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "data", "images")
VIEWER_FILE = os.path.join(BASE_DIR, "viewer.html")


def find_available_port(host: str, start_port: int, max_attempts: int = 100) -> int:
    for port in range(start_port, start_port + max_attempts):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind((host, port))
                return port
            except OSError:
                continue
    raise RuntimeError(
        f"No available port found in range {start_port}-{start_port + max_attempts - 1}"
    )


@app.get("/")
def viewer():
    return FileResponse(VIEWER_FILE)

@app.get("/list")
def list_images():
    if not os.path.isdir(IMAGE_DIR):
        raise HTTPException(status_code=404, detail=f"Image directory not found: {IMAGE_DIR}")
    return sorted(os.listdir(IMAGE_DIR))

@app.get("/image/{name}")
def get_image(name: str):
    image_path = os.path.join(IMAGE_DIR, name)
    if not os.path.isfile(image_path):
        raise HTTPException(status_code=404, detail=f"Image not found: {name}")
    return FileResponse(image_path)


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    start_port = int(os.environ.get("PORT", "8000"))
    port = find_available_port(host, start_port)

    if port != start_port:
        print(f"Port {start_port} is busy, switched to {port}.")

    print(f"Viewer running at http://{host}:{port}")
    uvicorn.run(app, host=host, port=port)

