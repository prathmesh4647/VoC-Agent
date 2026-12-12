from enum import Enum
from pydantic import BaseModel, Field

class Powertrain(str, Enum):
    petrol="petrol"; diesel="diesel"; ev="ev"; cng="cng"; hybrid="hybrid"; unknown="unknown"

class Subsystem(str, Enum):
    engine="engine"; transmission="transmission"
    battery_charging="battery_charging"; brakes="brakes"
    suspension_ride="suspension_ride"; steering="steering"
    ac_climate="ac_climate"; infotainment="infotainment"
    adas_safety="adas_safety"; electricals_lighting="electricals_lighting"
    body_build="body_build"; interior_nvh="interior_nvh"
    service_dealer="service_dealer"; mileage="mileage"
    pricing_value="pricing_value"; other="other"

class Sentiment(str, Enum):
    positive="positive"; negative="negative"; neutral="neutral"; mixed="mixed"

class PostTag(BaseModel):
    vehicle_model: str
    powertrain: Powertrain
    subsystem: Subsystem
    sentiment: Sentiment
    is_defect: bool = Field(description="True only if a fault or failure is described")
    evidence_quote: str = Field(description="Exact words copied from the post")
    confidence: float = Field(ge=0, le=1)