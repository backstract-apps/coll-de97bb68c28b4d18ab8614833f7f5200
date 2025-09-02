from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Employees(BaseModel):
    name: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    assigned_employee_id: Optional[int]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    assigned_employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    assigned_employee_id: Optional[int]=None


class ReadContacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    assigned_employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    assigned_employee_id: Optional[int]=None


class ReadOpportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    assigned_employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    description: Optional[str]=None


class ReadActivities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True




class PostEmployees(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    assigned_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    assigned_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    assigned_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutContactsContactId(BaseModel):
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    assigned_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    value: Optional[str]=None
    stage: Optional[str]=None
    assigned_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    value: Optional[str]=None
    stage: Optional[str]=None
    assigned_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesActivityId(BaseModel):
    activity_id: Optional[int]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True

