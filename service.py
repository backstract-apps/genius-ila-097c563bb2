from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            pass

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        raise HTTPException(
            status_code=422,
            detail=f"Improper format in datetime: {date_string}. Expected YYYY-MM-DD or DD-MM-YYYY",
        )


async def get_attendance_attendance_id(
    request: Request, db: Session, attendance_id: Union[int, float]
):

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.attendance_id == attendance_id))

    attendance_one = query.first()

    attendance_one = (
        (
            attendance_one.to_dict()
            if hasattr(attendance_one, "to_dict")
            else vars(attendance_one)
        )
        if attendance_one
        else attendance_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_one": attendance_one},
    }
    return res


async def put_attendance_attendance_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAttendanceAttendanceId,
):
    attendance_id: Union[int, float] = raw_data.attendance_id
    user_id: Union[int, float] = raw_data.user_id
    check_in: str = raw_data.check_in
    check_out: str = raw_data.check_out

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.attendance_id == attendance_id))
    attendance_edited_record = query.first()

    if attendance_edited_record:
        for key, value in {
            "user_id": user_id,
            "check_in": check_in,
            "check_out": check_out,
            "attendance_id": attendance_id,
        }.items():
            setattr(attendance_edited_record, key, value)

        db.commit()

        db.refresh(attendance_edited_record)

        attendance_edited_record = (
            attendance_edited_record.to_dict()
            if hasattr(attendance_edited_record, "to_dict")
            else vars(attendance_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_edited_record": attendance_edited_record},
    }
    return res


async def get_trainers(request: Request, db: Session):

    query = db.query(models.Trainers)

    trainers_all = query.all()
    trainers_all = (
        [new_data.to_dict() for new_data in trainers_all]
        if trainers_all
        else trainers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trainers_all": trainers_all},
    }
    return res


async def get_membership_plans_plan_id(
    request: Request, db: Session, plan_id: Union[int, float]
):

    query = db.query(models.MembershipPlans)
    query = query.filter(and_(models.MembershipPlans.plan_id == plan_id))

    membership_plans_one = query.first()

    membership_plans_one = (
        (
            membership_plans_one.to_dict()
            if hasattr(membership_plans_one, "to_dict")
            else vars(membership_plans_one)
        )
        if membership_plans_one
        else membership_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"membership_plans_one": membership_plans_one},
    }
    return res


async def get_memberships_membership_id(
    request: Request, db: Session, membership_id: Union[int, float]
):

    query = db.query(models.Memberships)
    query = query.filter(and_(models.Memberships.membership_id == membership_id))

    memberships_one = query.first()

    memberships_one = (
        (
            memberships_one.to_dict()
            if hasattr(memberships_one, "to_dict")
            else vars(memberships_one)
        )
        if memberships_one
        else memberships_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memberships_one": memberships_one},
    }
    return res


async def post_memberships(
    request: Request,
    db: Session,
    raw_data: schemas.PostMemberships,
):
    user_id: Union[int, float] = raw_data.user_id
    plan_id: Union[int, float] = raw_data.plan_id
    start_date: str = convert_to_datetime(raw_data.start_date)
    end_date: str = convert_to_datetime(raw_data.end_date)
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "plan_id": plan_id,
        "user_id": user_id,
        "end_date": end_date,
        "start_date": start_date,
    }
    new_memberships = models.Memberships(**record_to_be_added)
    db.add(new_memberships)
    db.commit()
    db.refresh(new_memberships)
    memberships_inserted_record = new_memberships.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memberships_inserted_record": memberships_inserted_record},
    }
    return res


async def put_memberships_membership_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMembershipsMembershipId,
):
    membership_id: Union[int, float] = raw_data.membership_id
    user_id: Union[int, float] = raw_data.user_id
    plan_id: Union[int, float] = raw_data.plan_id
    start_date: str = convert_to_datetime(raw_data.start_date)
    end_date: str = convert_to_datetime(raw_data.end_date)
    status: str = raw_data.status

    query = db.query(models.Memberships)
    query = query.filter(and_(models.Memberships.membership_id == membership_id))
    memberships_edited_record = query.first()

    if memberships_edited_record:
        for key, value in {
            "status": status,
            "plan_id": plan_id,
            "user_id": user_id,
            "end_date": end_date,
            "start_date": start_date,
            "membership_id": membership_id,
        }.items():
            setattr(memberships_edited_record, key, value)

        db.commit()

        db.refresh(memberships_edited_record)

        memberships_edited_record = (
            memberships_edited_record.to_dict()
            if hasattr(memberships_edited_record, "to_dict")
            else vars(memberships_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memberships_edited_record": memberships_edited_record},
    }
    return res


async def put_users_user_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersUserId,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    phone: str = raw_data.phone
    join_date: str = convert_to_datetime(raw_data.join_date)
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "email": email,
            "phone": phone,
            "user_id": user_id,
            "password": password,
            "join_date": join_date,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_workouts_workout_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWorkoutsWorkoutId,
):
    workout_id: Union[int, float] = raw_data.workout_id
    trainer_id: Union[int, float] = raw_data.trainer_id
    workout_name: str = raw_data.workout_name
    description: str = raw_data.description
    duration_minutes: Union[int, float] = raw_data.duration_minutes

    query = db.query(models.Workouts)
    query = query.filter(and_(models.Workouts.workout_id == workout_id))
    workouts_edited_record = query.first()

    if workouts_edited_record:
        for key, value in {
            "trainer_id": trainer_id,
            "workout_id": workout_id,
            "description": description,
            "workout_name": workout_name,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(workouts_edited_record, key, value)

        db.commit()

        db.refresh(workouts_edited_record)

        workouts_edited_record = (
            workouts_edited_record.to_dict()
            if hasattr(workouts_edited_record, "to_dict")
            else vars(workouts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workouts_edited_record": workouts_edited_record},
    }
    return res


async def delete_memberships_membership_id(
    request: Request, db: Session, membership_id: Union[int, float]
):

    query = db.query(models.Memberships)
    query = query.filter(and_(models.Memberships.membership_id == membership_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        memberships_deleted = record_to_delete.to_dict()
    else:
        memberships_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memberships_deleted": memberships_deleted},
    }
    return res


async def post_member_workouts(
    request: Request,
    db: Session,
    raw_data: schemas.PostMemberWorkouts,
):
    user_id: Union[int, float] = raw_data.user_id
    workout_id: Union[int, float] = raw_data.workout_id
    assigned_date: str = convert_to_datetime(raw_data.assigned_date)

    record_to_be_added = {
        "user_id": user_id,
        "workout_id": workout_id,
        "assigned_date": assigned_date,
    }
    new_member_workouts = models.MemberWorkouts(**record_to_be_added)
    db.add(new_member_workouts)
    db.commit()
    db.refresh(new_member_workouts)
    member_workouts_inserted_record = new_member_workouts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"member_workouts_inserted_record": member_workouts_inserted_record},
    }
    return res


async def put_member_workouts_member_workout_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMemberWorkoutsMemberWorkoutId,
):
    member_workout_id: Union[int, float] = raw_data.member_workout_id
    user_id: Union[int, float] = raw_data.user_id
    workout_id: Union[int, float] = raw_data.workout_id
    assigned_date: str = convert_to_datetime(raw_data.assigned_date)

    query = db.query(models.MemberWorkouts)
    query = query.filter(
        and_(models.MemberWorkouts.member_workout_id == member_workout_id)
    )
    member_workouts_edited_record = query.first()

    if member_workouts_edited_record:
        for key, value in {
            "user_id": user_id,
            "workout_id": workout_id,
            "assigned_date": assigned_date,
            "member_workout_id": member_workout_id,
        }.items():
            setattr(member_workouts_edited_record, key, value)

        db.commit()

        db.refresh(member_workouts_edited_record)

        member_workouts_edited_record = (
            member_workouts_edited_record.to_dict()
            if hasattr(member_workouts_edited_record, "to_dict")
            else vars(member_workouts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"member_workouts_edited_record": member_workouts_edited_record},
    }
    return res


async def get_memberships(request: Request, db: Session):

    query = db.query(models.Memberships)

    memberships_all = query.all()
    memberships_all = (
        [new_data.to_dict() for new_data in memberships_all]
        if memberships_all
        else memberships_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memberships_all": memberships_all},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    phone: str = raw_data.phone
    join_date: str = convert_to_datetime(raw_data.join_date)
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "role": role,
        "email": email,
        "phone": phone,
        "password": password,
        "join_date": join_date,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_membership_plans_plan_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMembershipPlansPlanId,
):
    plan_id: Union[int, float] = raw_data.plan_id
    plan_name: str = raw_data.plan_name
    duration_months: Union[int, float] = raw_data.duration_months
    price: str = raw_data.price
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.MembershipPlans)
    query = query.filter(and_(models.MembershipPlans.plan_id == plan_id))
    membership_plans_edited_record = query.first()

    if membership_plans_edited_record:
        for key, value in {
            "price": price,
            "plan_id": plan_id,
            "plan_name": plan_name,
            "created_at": created_at,
            "duration_months": duration_months,
        }.items():
            setattr(membership_plans_edited_record, key, value)

        db.commit()

        db.refresh(membership_plans_edited_record)

        membership_plans_edited_record = (
            membership_plans_edited_record.to_dict()
            if hasattr(membership_plans_edited_record, "to_dict")
            else vars(membership_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"membership_plans_edited_record": membership_plans_edited_record},
    }
    return res


async def get_workouts(request: Request, db: Session):

    query = db.query(models.Workouts)

    workouts_all = query.all()
    workouts_all = (
        [new_data.to_dict() for new_data in workouts_all]
        if workouts_all
        else workouts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workouts_all": workouts_all},
    }
    return res


async def get_workouts_workout_id(
    request: Request, db: Session, workout_id: Union[int, float]
):

    query = db.query(models.Workouts)
    query = query.filter(and_(models.Workouts.workout_id == workout_id))

    workouts_one = query.first()

    workouts_one = (
        (
            workouts_one.to_dict()
            if hasattr(workouts_one, "to_dict")
            else vars(workouts_one)
        )
        if workouts_one
        else workouts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workouts_one": workouts_one},
    }
    return res


async def post_workouts(
    request: Request,
    db: Session,
    raw_data: schemas.PostWorkouts,
):
    trainer_id: Union[int, float] = raw_data.trainer_id
    workout_name: str = raw_data.workout_name
    description: str = raw_data.description
    duration_minutes: Union[int, float] = raw_data.duration_minutes

    record_to_be_added = {
        "trainer_id": trainer_id,
        "description": description,
        "workout_name": workout_name,
        "duration_minutes": duration_minutes,
    }
    new_workouts = models.Workouts(**record_to_be_added)
    db.add(new_workouts)
    db.commit()
    db.refresh(new_workouts)
    workouts_inserted_record = new_workouts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workouts_inserted_record": workouts_inserted_record},
    }
    return res


async def get_membership_plans(request: Request, db: Session):

    query = db.query(models.MembershipPlans)

    membership_plans_all = query.all()
    membership_plans_all = (
        [new_data.to_dict() for new_data in membership_plans_all]
        if membership_plans_all
        else membership_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"membership_plans_all": membership_plans_all},
    }
    return res


async def delete_membership_plans_plan_id(
    request: Request, db: Session, plan_id: Union[int, float]
):

    query = db.query(models.MembershipPlans)
    query = query.filter(and_(models.MembershipPlans.plan_id == plan_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        membership_plans_deleted = record_to_delete.to_dict()
    else:
        membership_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"membership_plans_deleted": membership_plans_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_user_id(request: Request, db: Session, user_id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def delete_users_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_attendance(request: Request, db: Session):

    query = db.query(models.Attendance)

    attendance_all = query.all()
    attendance_all = (
        [new_data.to_dict() for new_data in attendance_all]
        if attendance_all
        else attendance_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_all": attendance_all},
    }
    return res


async def post_attendance(
    request: Request,
    db: Session,
    raw_data: schemas.PostAttendance,
):
    user_id: Union[int, float] = raw_data.user_id
    check_in: str = raw_data.check_in
    check_out: str = raw_data.check_out

    record_to_be_added = {
        "user_id": user_id,
        "check_in": check_in,
        "check_out": check_out,
    }
    new_attendance = models.Attendance(**record_to_be_added)
    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)
    attendance_inserted_record = new_attendance.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_inserted_record": attendance_inserted_record},
    }
    return res


async def delete_member_workouts_member_workout_id(
    request: Request, db: Session, member_workout_id: Union[int, float]
):

    query = db.query(models.MemberWorkouts)
    query = query.filter(
        and_(models.MemberWorkouts.member_workout_id == member_workout_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        member_workouts_deleted = record_to_delete.to_dict()
    else:
        member_workouts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"member_workouts_deleted": member_workouts_deleted},
    }
    return res


async def get_payments_payment_id(
    request: Request, db: Session, payment_id: Union[int, float]
):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.payment_id == payment_id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_trainers(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrainers,
):
    user_id: Union[int, float] = raw_data.user_id
    specialization: str = raw_data.specialization
    experience_years: Union[int, float] = raw_data.experience_years

    record_to_be_added = {
        "user_id": user_id,
        "specialization": specialization,
        "experience_years": experience_years,
    }
    new_trainers = models.Trainers(**record_to_be_added)
    db.add(new_trainers)
    db.commit()
    db.refresh(new_trainers)
    trainers_inserted_record = new_trainers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trainers_inserted_record": trainers_inserted_record},
    }
    return res


async def delete_trainers_trainer_id(
    request: Request, db: Session, trainer_id: Union[int, float]
):

    query = db.query(models.Trainers)
    query = query.filter(and_(models.Trainers.trainer_id == trainer_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trainers_deleted = record_to_delete.to_dict()
    else:
        trainers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trainers_deleted": trainers_deleted},
    }
    return res


async def get_member_workouts(request: Request, db: Session):

    query = db.query(models.MemberWorkouts)

    member_workouts_all = query.all()
    member_workouts_all = (
        [new_data.to_dict() for new_data in member_workouts_all]
        if member_workouts_all
        else member_workouts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"member_workouts_all": member_workouts_all},
    }
    return res


async def get_member_workouts_member_workout_id(
    request: Request, db: Session, member_workout_id: Union[int, float]
):

    query = db.query(models.MemberWorkouts)
    query = query.filter(
        and_(models.MemberWorkouts.member_workout_id == member_workout_id)
    )

    member_workouts_one = query.first()

    member_workouts_one = (
        (
            member_workouts_one.to_dict()
            if hasattr(member_workouts_one, "to_dict")
            else vars(member_workouts_one)
        )
        if member_workouts_one
        else member_workouts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"member_workouts_one": member_workouts_one},
    }
    return res


async def put_trainers_trainer_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrainersTrainerId,
):
    trainer_id: Union[int, float] = raw_data.trainer_id
    user_id: Union[int, float] = raw_data.user_id
    specialization: str = raw_data.specialization
    experience_years: Union[int, float] = raw_data.experience_years

    query = db.query(models.Trainers)
    query = query.filter(and_(models.Trainers.trainer_id == trainer_id))
    trainers_edited_record = query.first()

    if trainers_edited_record:
        for key, value in {
            "user_id": user_id,
            "trainer_id": trainer_id,
            "specialization": specialization,
            "experience_years": experience_years,
        }.items():
            setattr(trainers_edited_record, key, value)

        db.commit()

        db.refresh(trainers_edited_record)

        trainers_edited_record = (
            trainers_edited_record.to_dict()
            if hasattr(trainers_edited_record, "to_dict")
            else vars(trainers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trainers_edited_record": trainers_edited_record},
    }
    return res


async def get_payments(request: Request, db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    user_id: Union[int, float] = raw_data.user_id
    membership_id: Union[int, float] = raw_data.membership_id
    amount: str = raw_data.amount
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    payment_method: str = raw_data.payment_method

    record_to_be_added = {
        "amount": amount,
        "user_id": user_id,
        "payment_date": payment_date,
        "membership_id": membership_id,
        "payment_method": payment_method,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_payment_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsPaymentId,
):
    payment_id: Union[int, float] = raw_data.payment_id
    user_id: Union[int, float] = raw_data.user_id
    membership_id: Union[int, float] = raw_data.membership_id
    amount: str = raw_data.amount
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    payment_method: str = raw_data.payment_method

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.payment_id == payment_id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "amount": amount,
            "user_id": user_id,
            "payment_id": payment_id,
            "payment_date": payment_date,
            "membership_id": membership_id,
            "payment_method": payment_method,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_payment_id(
    request: Request, db: Session, payment_id: Union[int, float]
):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.payment_id == payment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_trainers_trainer_id(
    request: Request, db: Session, trainer_id: Union[int, float]
):

    query = db.query(models.Trainers)
    query = query.filter(and_(models.Trainers.trainer_id == trainer_id))

    trainers_one = query.first()

    trainers_one = (
        (
            trainers_one.to_dict()
            if hasattr(trainers_one, "to_dict")
            else vars(trainers_one)
        )
        if trainers_one
        else trainers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trainers_one": trainers_one},
    }
    return res


async def delete_attendance_attendance_id(
    request: Request, db: Session, attendance_id: Union[int, float]
):

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.attendance_id == attendance_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_deleted = record_to_delete.to_dict()
    else:
        attendance_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_deleted": attendance_deleted},
    }
    return res


async def post_membership_plans(
    request: Request,
    db: Session,
    raw_data: schemas.PostMembershipPlans,
):
    plan_name: str = raw_data.plan_name
    duration_months: Union[int, float] = raw_data.duration_months
    price: str = raw_data.price
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "price": price,
        "plan_name": plan_name,
        "created_at": created_at,
        "duration_months": duration_months,
    }
    new_membership_plans = models.MembershipPlans(**record_to_be_added)
    db.add(new_membership_plans)
    db.commit()
    db.refresh(new_membership_plans)
    membership_plans_inserted_record = new_membership_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"membership_plans_inserted_record": membership_plans_inserted_record},
    }
    return res


async def delete_workouts_workout_id(
    request: Request, db: Session, workout_id: Union[int, float]
):

    query = db.query(models.Workouts)
    query = query.filter(and_(models.Workouts.workout_id == workout_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workouts_deleted = record_to_delete.to_dict()
    else:
        workouts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workouts_deleted": workouts_deleted},
    }
    return res
