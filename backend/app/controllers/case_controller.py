from motor.motor_asyncio import AsyncIOMotorDatabase
from app.services.case_service import CaseService
from app.dao.case_dao import CaseDAO
from app.models.schemas.case import CaseCreateSchema, CaseUpdateSchema, CaseListParams
from app.utils.response_utils import success_response, paginated_response
from app.logger import get_logger

logger = get_logger(__name__)


class CaseController:
    def __init__(self, db: AsyncIOMotorDatabase):
        dao = CaseDAO(db)
        self.service = CaseService(dao)

    async def create_case(self, data: CaseCreateSchema, user: dict) -> dict:
        logger.info(f"Controller: create_case | user={user['_id']}")
        case = await self.service.create_case(data.model_dump(), user)
        return success_response(case, "Case created successfully")

    async def get_case(self, case_id: str, user: dict) -> dict:
        logger.info(f"Controller: get_case | id={case_id} user={user['_id']}")
        case = await self.service.get_case(case_id)
        return success_response(case)

    async def list_cases(self, params: CaseListParams, user: dict) -> dict:
        logger.info(f"Controller: list_cases | user={user['_id']} page={params.page}")
        cases, total = await self.service.list_cases(
            page=params.page,
            limit=params.limit,
            status=params.status,
            case_type=params.case_type,
            assigned_attorney=params.assigned_attorney,
            search=params.search,
        )
        return paginated_response(cases, total, params.page, params.limit)

    async def update_case(
        self, case_id: str, data: CaseUpdateSchema, user: dict
    ) -> dict:
        logger.info(f"Controller: update_case | id={case_id} user={user['_id']}")
        case = await self.service.update_case(case_id, data.model_dump(), user)
        return success_response(case, "Case updated successfully")
