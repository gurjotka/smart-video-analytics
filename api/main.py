
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from api.routes.health import router as health_router
from api.routes.tracks import router as tracks_router
from api.routes.analytics import router as analytics_router
from api.routes.cameras import router as camera_router
from api.routes.websocket import router as websocket_router
from api.routes.dashboard import router as dashboard_router


app = FastAPI(
    title="Smart Video Analytics API",
    version="1.0.0"
)

app.mount(
    "/static",
    StaticFiles(directory="api/static"),
    name="static"
)

templates = Jinja2Templates(
    directory="api/templates"
)

app.include_router(health_router)
app.include_router(tracks_router)
app.include_router(analytics_router)
app.include_router(camera_router)
app.include_router(websocket_router)
app.include_router(dashboard_router)