import hashlib
from datetime import datetime
import httpx
from influxdb_client import Point
from utils.jsonpath_utils import extract_field
from services.influx import write_point
from core.state import last_hash
from api.models import APIConfig

async def fetch_and_track(api: APIConfig):
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.request(
                api.method,
                api.url,
                headers=api.headers,
                json=api.body,
                timeout=30
            )
            resp.raise_for_status()
            data = resp.json()

            # with open(f"{api.name}-{int(datetime.now().timestamp())}.json", "w") as f:
            #     print(data, file=f, flush=True)

            # Hash JSON for full change detection
            data_str = str(data).encode("utf-8")
            new_hash = hashlib.sha256(data_str).hexdigest()
            changed = last_hash.get(api.name) != new_hash
            last_hash[api.name] = new_hash

            p = (
                Point("api_tracking")
                .tag("api_name", api.name)
                .field("status", resp.status_code)
                .field("changed", int(changed))
                .time(datetime.utcnow())
            )

            # Extract fields with JSONPath
            if api.fields:
                for field_name, expr in api.fields.items():
                    value = extract_field(data, expr)
                    if isinstance(value, (int, float)):
                        p = p.field(field_name, value)
                    else:
                        p = p.field(field_name, str(value))

            write_point(p)

            with open(f"{api.name}.txt", "a") as f:
                print(p, file=f, flush=True)

    except httpx.RequestError as exc:
        print(exc)
    except Exception as e:
        p = (
            Point("api_tracking")
            .tag("api_name", api.name)
            .field("error", str(e))
            .time(datetime.utcnow())
        )
        write_point(p)
