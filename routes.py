from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from middleware.application_middleware import default_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/attendance/attendance_id/')
async def get_attendance_attendance_id(request: Request, query: schemas.GetAttendanceAttendanceIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_attendance_attendance_id(request, db, query.attendance_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/attendance/attendance_id/')
async def put_attendance_attendance_id(request: Request, raw_data: schemas.PutAttendanceAttendanceId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_attendance_attendance_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/trainers/')
async def get_trainers(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_trainers(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/membership_plans/plan_id/')
async def get_membership_plans_plan_id(request: Request, query: schemas.GetMembershipPlansPlanIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_membership_plans_plan_id(request, db, query.plan_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/memberships/membership_id/')
async def get_memberships_membership_id(request: Request, query: schemas.GetMembershipsMembershipIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_memberships_membership_id(request, db, query.membership_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/memberships/')
async def post_memberships(request: Request, raw_data: schemas.PostMemberships, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_memberships(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/memberships/membership_id/')
async def put_memberships_membership_id(request: Request, raw_data: schemas.PutMembershipsMembershipId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_memberships_membership_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/user_id/')
async def put_users_user_id(request: Request, raw_data: schemas.PutUsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/workouts/workout_id/')
async def put_workouts_workout_id(request: Request, raw_data: schemas.PutWorkoutsWorkoutId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_workouts_workout_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/memberships/membership_id/')
async def delete_memberships_membership_id(request: Request, query: schemas.DeleteMembershipsMembershipIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_memberships_membership_id(request, db, query.membership_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/member_workouts/')
async def post_member_workouts(request: Request, raw_data: schemas.PostMemberWorkouts, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_member_workouts(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/member_workouts/member_workout_id/')
async def put_member_workouts_member_workout_id(request: Request, raw_data: schemas.PutMemberWorkoutsMemberWorkoutId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_member_workouts_member_workout_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/memberships/')
async def get_memberships(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_memberships(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(request: Request, raw_data: schemas.PostUsers, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/membership_plans/plan_id/')
async def put_membership_plans_plan_id(request: Request, raw_data: schemas.PutMembershipPlansPlanId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_membership_plans_plan_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/workouts/')
async def get_workouts(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_workouts(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/workouts/workout_id/')
async def get_workouts_workout_id(request: Request, query: schemas.GetWorkoutsWorkoutIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_workouts_workout_id(request, db, query.workout_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/workouts/')
async def post_workouts(request: Request, raw_data: schemas.PostWorkouts, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_workouts(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/membership_plans/')
async def get_membership_plans(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_membership_plans(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/membership_plans/plan_id/')
async def delete_membership_plans_plan_id(request: Request, query: schemas.DeleteMembershipPlansPlanIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_membership_plans_plan_id(request, db, query.plan_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/user_id/')
async def get_users_user_id(request: Request, query: schemas.GetUsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/user_id/')
async def delete_users_user_id(request: Request, query: schemas.DeleteUsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/attendance/')
async def get_attendance(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_attendance(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/attendance/')
async def post_attendance(request: Request, raw_data: schemas.PostAttendance, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_attendance(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/member_workouts/member_workout_id/')
async def delete_member_workouts_member_workout_id(request: Request, query: schemas.DeleteMemberWorkoutsMemberWorkoutIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_member_workouts_member_workout_id(request, db, query.member_workout_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/payments/payment_id/')
async def get_payments_payment_id(request: Request, query: schemas.GetPaymentsPaymentIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_payments_payment_id(request, db, query.payment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/trainers/')
async def post_trainers(request: Request, raw_data: schemas.PostTrainers, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_trainers(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/trainers/trainer_id/')
async def delete_trainers_trainer_id(request: Request, query: schemas.DeleteTrainersTrainerIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_trainers_trainer_id(request, db, query.trainer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/member_workouts/')
async def get_member_workouts(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_member_workouts(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/member_workouts/member_workout_id/')
async def get_member_workouts_member_workout_id(request: Request, query: schemas.GetMemberWorkoutsMemberWorkoutIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_member_workouts_member_workout_id(request, db, query.member_workout_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/trainers/trainer_id/')
async def put_trainers_trainer_id(request: Request, raw_data: schemas.PutTrainersTrainerId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_trainers_trainer_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/payments/')
async def get_payments(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_payments(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/payments/')
async def post_payments(request: Request, raw_data: schemas.PostPayments, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_payments(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/payments/payment_id/')
async def put_payments_payment_id(request: Request, raw_data: schemas.PutPaymentsPaymentId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_payments_payment_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/payments/payment_id/')
async def delete_payments_payment_id(request: Request, query: schemas.DeletePaymentsPaymentIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_payments_payment_id(request, db, query.payment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/trainers/trainer_id/')
async def get_trainers_trainer_id(request: Request, query: schemas.GetTrainersTrainerIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_trainers_trainer_id(request, db, query.trainer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/attendance/attendance_id/')
async def delete_attendance_attendance_id(request: Request, query: schemas.DeleteAttendanceAttendanceIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_attendance_attendance_id(request, db, query.attendance_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/membership_plans/')
async def post_membership_plans(request: Request, raw_data: schemas.PostMembershipPlans, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_membership_plans(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/workouts/workout_id/')
async def delete_workouts_workout_id(request: Request, query: schemas.DeleteWorkoutsWorkoutIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_workouts_workout_id(request, db, query.workout_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

