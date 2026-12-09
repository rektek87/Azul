from urllib.parse import urlparse
from js import Response
from worker import WorkerEntrypoint


class Azul(WorkerEntrypoint):

    async def fetch(self, request, env, ctx):
        path = urlparse(request.url).path
        if path == "/api":
            return Response.json({"status": "active"})
        return Response.json({"error": "Not Found"}, status=404)
