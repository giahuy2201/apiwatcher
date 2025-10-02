from influxdb_client import InfluxDBClient, Point, WriteOptions
import os

client = InfluxDBClient(
    url=os.getenv("INFLUX_URL"),
    token=os.getenv("INFLUX_TOKEN"),
    org=os.getenv("INFLUX_ORG")
)
write_api = client.write_api(write_options=WriteOptions(batch_size=1))

def write_point(point: Point):
    write_api.write(bucket=os.getenv("INFLUX_BUCKET"), record=point)
