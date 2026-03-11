from app.dao.case_dao import CaseDAO
from app.exceptions import (
    ResourceNotFoundException,
    ConflictException,
    ValidationException,
    ForbiddenException,
)
from app.models.domain.case import VALID_STATUS_TRANSITIONS
from app.utils.id_generator import generate_case_number
from app.utils.date_utils import utc_now
from app.logger import get_logger

logger = get_logger(__name__)


class CaseService:
    def __init__(self, dao: CaseDAO):
        self.dao = dao

    async def create_case(self, data: dict, user: dict) -> dict:
        role = user.get("role", "")
        if role not in ("admin", "attorney"):
            raise ForbiddenException("create cases — only admin and attorney roles are allowed")

        logger.info(f"Creating case | user={user['_id']} title={data['title']}")
        case_number = generate_case_number()
        while await self.dao.find_by_case_number_exists(case_number):
            case_number = generate_case_number()

        now = utc_now()
        filing_date = data.get("filing_date") or now.strftime("%Y-%m-%d")
        case_doc = {
            "case_number": case_number,
            "title": data["title"],
            "client_name": data["client_name"],
            "case_type": data["case_type"],
            "description": data["description"],
            "assigned_attorney": data.get("assigned_attorney") or user.get("name", ""),
            "status": "open",
            "filing_date": filing_date,
            "created_by": user["_id"],
            "created_by_name": user.get("name", ""),
            "version": 1,
            "created_at": now,
            "updated_at": now,
        }
        result = await self.dao.create(case_doc)
        logger.info(f"Case created | case_number={case_number}")
        return self._serialize(result)

    async def get_case(self, case_id: str) -> dict:
        logger.info(f"Fetching case | id={case_id}")
        case = await self.dao.find_by_id(case_id)
        if not case:
            logger.warning(f"Case not found | id={case_id}")
            raise ResourceNotFoundException("Case", case_id)
        return self._serialize(case)

    async def list_cases(
        self,
        page: int,
        limit: int,
        status: str | None = None,
        case_type: str | None = None,
        assigned_attorney: str | None = None,
        search: str | None = None,
    ) -> tuple[list[dict], int]:
        logger.info(f"Listing cases | page={page} limit={limit} status={status}")
        filter_dict: dict = {}
        if status:
            filter_dict["status"] = status
        if case_type:
            filter_dict["case_type"] = case_type
        if assigned_attorney:
            filter_dict["assigned_attorney"] = {"$regex": assigned_attorney, "$options": "i"}
        if search:
            filter_dict["$or"] = [
                {"title": {"$regex": search, "$options": "i"}},
                {"case_number": {"$regex": search, "$options": "i"}},
                {"client_name": {"$regex": search, "$options": "i"}},
                {"description": {"$regex": search, "$options": "i"}},
            ]

        skip = (page - 1) * limit
        cases = await self.dao.find_many(filter_dict, skip, limit)
        total = await self.dao.count(filter_dict)
        return [self._serialize(c) for c in cases], total

    async def update_case(self, case_id: str, data: dict, user: dict) -> dict:
        role = user.get("role", "")
        if role not in ("admin", "attorney"):
            raise ForbiddenException("update cases — only admin and attorney roles are allowed")

        logger.info(f"Updating case | id={case_id} user={user['_id']}")
        version = data.pop("version")
        existing = await self.dao.find_by_id(case_id)
        if not existing:
            logger.warning(f"Case not found for update | id={case_id}")
            raise ResourceNotFoundException("Case", case_id)

        if "status" in data and data["status"]:
            current_status = existing["status"]
            new_status = data["status"]
            allowed = VALID_STATUS_TRANSITIONS.get(current_status, [])
            if new_status not in allowed:
                msg = f"Cannot transition from '{current_status}' to '{new_status}'"
                logger.warning(f"Invalid status transition | {msg}")
                raise ValidationException(msg)

        update_data = {k: v for k, v in data.items() if v is not None}
        update_data["updated_at"] = utc_now()

        result = await self.dao.update(case_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={case_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Case updated | id={case_id}")
        return self._serialize(result)

    @staticmethod
    def _serialize(doc: dict) -> dict:
        doc["_id"] = str(doc["_id"])
        if doc.get("created_at"):
            doc["created_at"] = doc["created_at"].isoformat()
        if doc.get("updated_at"):
            doc["updated_at"] = doc["updated_at"].isoformat()
        return doc
