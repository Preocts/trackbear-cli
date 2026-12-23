from __future__ import annotations

import dataclasses

from trackbear_api import TrackBearClient

from .config import get_config

_APP_NAME = "Test App"


def list_projects() -> list[dict[str, str | int]]:
    """List all projects available."""
    config = get_config()
    client = TrackBearClient(_APP_NAME, api_token=config.auth_token)

    results = list(client.project.list())

    results.sort(key=lambda a: a.last_updated if a.last_updated else "", reverse=True)

    parsed_results: list[dict[str, str | int]] = []
    for result in results:
        parsed_results.append(
            {
                "id": result.id,
                "title": result.title,
                "last_updated": result.last_updated or "",
                **dataclasses.asdict(result.totals),
            }
        )

    return parsed_results


if __name__ == "__main__":
    import pprint

    pprint.pprint(list_projects())
