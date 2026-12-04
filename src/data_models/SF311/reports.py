from math import nan, isnan
from typing import Any, Annotated, Optional, TypeVar
from datetime import datetime
from data_models.SF311.fields import *
from pydantic import BaseModel, HttpUrl, Field, computed_field
from pydantic.functional_validators import AfterValidator, BeforeValidator
from utils.helpers import primary_type_or_na_or_redacted, primary_type_or_redacted, coerce_nan_to_none, compare_if_numeric, coerce_nan_to, coerce_str_to_number, numeric_str_to_float
from utils.regex import numeric_re, redacted_re, na_re, missing_field_re, not_provided_re


def coerce_nan_to_none(x: Any) -> Any:
    if isinstance(x, float) and isnan(x):
        return None
    return x

T = TypeVar('T')

NoneOrNan = Annotated[Optional[T], BeforeValidator(coerce_nan_to_none)]

class Cases(BaseModel):
    case_id: int = Field(alias='CaseID') # str = Field(alias='CaseID', pattern='\d+')
    opened: datetime = Field(alias='Opened')
    closed: Annotated[datetime | str, AfterValidator(lambda x: primary_type_or_na_or_redacted(x, datetime)), Field(alias='Closed')]
    updated: Annotated[datetime | str, AfterValidator(lambda x: primary_type_or_na_or_redacted(x, datetime)), Field(alias='Updated')]
    status: str = Field(alias='Status')
    #status_note: NoneOrNan[str] = Field(alias='Status Notes')
    status_note: str | NoneOrNan = Field(alias='Status Notes')
    responsible_agency: str = Field(alias='Responsible Agency')
    category: str = Field(alias='Category')
    request_type: str = Field(alias='Request Type')
    #request_details: NoneOrNan[str] = Field(alias='Request Details')
    request_details: str | NoneOrNan = Field(alias='Request Details')
    #address: NoneOrNan[str] = Field(alias='Address')
    address: str | NoneOrNan = Field(alias='Address')
    #street_address: NoneOrNan[str] = Field(alias='Street Address')
    street_address: str | NoneOrNan = Field(alias='Street Address')
    #supervisor_district: NoneOrNan[int] = Field(alias='Supervisor District')
    supervisor_district: int | NoneOrNan = Field(alias='Supervisor District')
    #neighborhood: NoneOrNan[str] = Field(alias='Neighborhood')
    neighborhood: str | NoneOrNan = Field(alias='Neighborhood')
    #analysis_neighborhood: NoneOrNan[str] = Field(alias='Analysis Neighborhood')
    analysis_neighborhood: str | NoneOrNan = Field(alias='Analysis Neighborhood')
    #police_district: NoneOrNan[str] = Field(alias='Police District')
    police_district: str | NoneOrNan = Field(alias='Police District')
    #latitude: NoneOrNan[float] = Field(alias='Latitude')
    latitude: float | NoneOrNan = Field(alias='Latitude')
    #longitude: NoneOrNan[float] = Field(alias='Longitude')
    longitude: float | NoneOrNan = Field(alias='Longitude')
    #point: NoneOrNan[float] = Field(alias='point_geom')
    source: str = Field(alias='Source')
    #media_url: NoneOrNan[HttpUrl] = Field(alias='Media URL')
    media_url: HttpUrl | NoneOrNan = Field(alias='Media URL')
    #bos_2012: NoneOrNan[int] = Field(alias='BOS_2012')
    bos_2012: int | NoneOrNan = Field(alias='BOS_2012')
    data_as_of: datetime = Field(alias='data_as_of', strict=False)
    data_loaded_at: datetime = Field(alias='data_loaded_at', strict=False)

