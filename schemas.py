from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Attendance(BaseModel):
    user_id: int
    check_in: Any
    check_out: Optional[Any]=None


class ReadAttendance(BaseModel):
    user_id: int
    check_in: Any
    check_out: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: str
    password: str
    role: Optional[Any]=None
    phone: Optional[str]=None
    join_date: Optional[Any]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    name: str
    email: str
    password: str
    role: Optional[Any]=None
    phone: Optional[str]=None
    join_date: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class MemberWorkouts(BaseModel):
    user_id: int
    workout_id: int
    assigned_date: Optional[Any]=None


class ReadMemberWorkouts(BaseModel):
    user_id: int
    workout_id: int
    assigned_date: Optional[Any]=None
    class Config:
        from_attributes = True


class Workouts(BaseModel):
    trainer_id: int
    workout_name: str
    description: Optional[str]=None
    duration_minutes: Optional[Union[int, float]]=None


class ReadWorkouts(BaseModel):
    trainer_id: int
    workout_name: str
    description: Optional[str]=None
    duration_minutes: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Trainers(BaseModel):
    user_id: int
    specialization: Optional[str]=None
    experience_years: Optional[Union[int, float]]=None


class ReadTrainers(BaseModel):
    user_id: int
    specialization: Optional[str]=None
    experience_years: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class MembershipPlans(BaseModel):
    plan_name: str
    duration_months: int
    price: Any
    created_at: Optional[datetime.time]=None


class ReadMembershipPlans(BaseModel):
    plan_name: str
    duration_months: int
    price: Any
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Memberships(BaseModel):
    user_id: int
    plan_id: int
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[Any]=None


class ReadMemberships(BaseModel):
    user_id: int
    plan_id: int
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    user_id: int
    membership_id: int
    amount: Any
    payment_date: Optional[Any]=None
    payment_method: Optional[Any]=None


class ReadPayments(BaseModel):
    user_id: int
    membership_id: int
    amount: Any
    payment_date: Optional[Any]=None
    payment_method: Optional[Any]=None
    class Config:
        from_attributes = True




class PutAttendanceAttendanceId(BaseModel):
    attendance_id: Any = Field(...)
    user_id: Any = Field(...)
    check_in: str = Field(..., max_length=100)
    check_out: Optional[str]=None

    class Config:
        from_attributes = True



class PostMemberships(BaseModel):
    user_id: Any = Field(...)
    plan_id: Any = Field(...)
    start_date: Optional[str]=None
    end_date: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutMembershipsMembershipId(BaseModel):
    membership_id: Any = Field(...)
    user_id: Any = Field(...)
    plan_id: Any = Field(...)
    start_date: Optional[str]=None
    end_date: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Any = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    phone: Optional[str]=None
    join_date: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutWorkoutsWorkoutId(BaseModel):
    workout_id: Any = Field(...)
    trainer_id: Any = Field(...)
    workout_name: str = Field(..., max_length=100)
    description: Optional[str]=None
    duration_minutes: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMemberWorkouts(BaseModel):
    user_id: Any = Field(...)
    workout_id: Any = Field(...)
    assigned_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutMemberWorkoutsMemberWorkoutId(BaseModel):
    member_workout_id: Any = Field(...)
    user_id: Any = Field(...)
    workout_id: Any = Field(...)
    assigned_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    phone: Optional[str]=None
    join_date: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMembershipPlansPlanId(BaseModel):
    plan_id: Any = Field(...)
    plan_name: str = Field(..., max_length=100)
    duration_months: Any = Field(...)
    price: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostWorkouts(BaseModel):
    trainer_id: Any = Field(...)
    workout_name: str = Field(..., max_length=100)
    description: Optional[str]=None
    duration_minutes: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAttendance(BaseModel):
    user_id: Any = Field(...)
    check_in: str = Field(..., max_length=100)
    check_out: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrainers(BaseModel):
    user_id: Any = Field(...)
    specialization: Optional[str]=None
    experience_years: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTrainersTrainerId(BaseModel):
    trainer_id: Any = Field(...)
    user_id: Any = Field(...)
    specialization: Optional[str]=None
    experience_years: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    user_id: Any = Field(...)
    membership_id: Any = Field(...)
    amount: str = Field(..., max_length=100)
    payment_date: Optional[str]=None
    payment_method: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsPaymentId(BaseModel):
    payment_id: Any = Field(...)
    user_id: Any = Field(...)
    membership_id: Any = Field(...)
    amount: str = Field(..., max_length=100)
    payment_date: Optional[str]=None
    payment_method: Optional[str]=None

    class Config:
        from_attributes = True



class PostMembershipPlans(BaseModel):
    plan_name: str = Field(..., max_length=100)
    duration_months: Any = Field(...)
    price: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAttendanceAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_attendance_id"""
    attendance_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetMembershipPlansPlanIdQueryParams(BaseModel):
    """Query parameter validation for get_membership_plans_plan_id"""
    plan_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetMembershipsMembershipIdQueryParams(BaseModel):
    """Query parameter validation for get_memberships_membership_id"""
    membership_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMembershipsMembershipIdQueryParams(BaseModel):
    """Query parameter validation for delete_memberships_membership_id"""
    membership_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetWorkoutsWorkoutIdQueryParams(BaseModel):
    """Query parameter validation for get_workouts_workout_id"""
    workout_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMembershipPlansPlanIdQueryParams(BaseModel):
    """Query parameter validation for delete_membership_plans_plan_id"""
    plan_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteMemberWorkoutsMemberWorkoutIdQueryParams(BaseModel):
    """Query parameter validation for delete_member_workouts_member_workout_id"""
    member_workout_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetPaymentsPaymentIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_payment_id"""
    payment_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTrainersTrainerIdQueryParams(BaseModel):
    """Query parameter validation for delete_trainers_trainer_id"""
    trainer_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetMemberWorkoutsMemberWorkoutIdQueryParams(BaseModel):
    """Query parameter validation for get_member_workouts_member_workout_id"""
    member_workout_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeletePaymentsPaymentIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_payment_id"""
    payment_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetTrainersTrainerIdQueryParams(BaseModel):
    """Query parameter validation for get_trainers_trainer_id"""
    trainer_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteAttendanceAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_attendance_id"""
    attendance_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteWorkoutsWorkoutIdQueryParams(BaseModel):
    """Query parameter validation for delete_workouts_workout_id"""
    workout_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
