from js import Response
from worker import WorkerEntrypoint
from azul_agi import main
class Azul(WorkerEntrypoint):
    async def fetch(self, request, env, ctx):
        # Handle your specific API path
        if "/api" in request.url:
            return Response.json({"status": "active", "data": "Azul system operational"})
        return Response.json({"error": "Not Found"}, status=404)
