from js import Response
from worker import WorkerEntrypoint
from azul_agi import AzulCore  # deterministic core logic

class Azul(WorkerEntrypoint):
    async def fetch(self, request, env, ctx):
        url = request.url

        if "/api" in url:
            # Execute deterministic logic
            result = AzulCore.process(request)
            return Response.json(result, status=200)

        # Explicit fallback for everything else
        return Response.json({"error": "Route not matched"}, status=404)
