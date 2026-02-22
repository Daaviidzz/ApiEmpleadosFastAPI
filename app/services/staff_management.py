from fastapi import Depends, HTTPException
from sqlmodel import Session, select

from app.db.session import get_session
from app.models.staff import Staff
from app.schemas.staff import StaffCreate, StaffResponse, StaffUpdate

class StaffManagementService:
    def __init__(self, session: Session = Depends(get_session)):
        self.database_session = session

    def create_new(self, staff_data: StaffCreate) -> StaffResponse:
        new_staff = Staff(**staff_data.model_dump())
        self.database_session.add(new_staff)
        self.database_session.commit()
        self.database_session.refresh(new_staff)
        return StaffResponse(**new_staff.model_dump())

    def retrieve_all(self):
        query = select(Staff)
        return self.database_session.exec(query).all()

    def retrieve_by_id(self, staff_id: int):
        return self.database_session.get(Staff, staff_id)

    def modify_existing(self, staff_id: int, staff_data: StaffUpdate) -> Staff:
        staff_member = self.database_session.get(Staff, staff_id)
        if not staff_member:
            raise HTTPException(status_code=404, detail="Staff member not found")

        update_data = staff_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(staff_member, field, value)

        self.database_session.add(staff_member)
        self.database_session.commit()
        self.database_session.refresh(staff_member)
        return staff_member

    def remove_by_id(self, staff_id: int):
        staff_member = self.database_session.get(Staff, staff_id)
        if not staff_member:
            raise HTTPException(status_code=404, detail="Staff member not found")
        
        self.database_session.delete(staff_member)
        self.database_session.commit()
        return {"message": "Staff member removed successfully"}
