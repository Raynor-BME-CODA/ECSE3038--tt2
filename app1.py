from pydantic import BaseModel


class SensorReading(BaseModel):
    device_id: str
    tenperature: float
    humidity: float
    battery: int

new_reading = SensorReading(device_id="0001", temperature=34.2, humidity=80, battery=97)

print(new_reading)