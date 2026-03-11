from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from pymongo import ReturnDocument


class CaseDAO:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.cases

    async def create(self, data: dict) -> dict:
        result = await self.collection.insert_one(data)
        data["_id"] = result.inserted_id
        return data

    async def find_by_id(self, case_id: str) -> dict | None:
        return await self.collection.find_one({"_id": ObjectId(case_id)})

    async def find_by_case_number(self, case_number: str) -> dict | None:
        return await self.collection.find_one({"case_number": case_number})

    async def update(self, case_id: str, version: int, data: dict) -> dict | None:
        return await self.collection.find_one_and_update(
            {"_id": ObjectId(case_id), "version": version},
            {"$set": data, "$inc": {"version": 1}},
            return_document=ReturnDocument.AFTER,
        )

    async def find_many(self, filter_dict: dict, skip: int, limit: int) -> list[dict]:
        cursor = (
            self.collection.find(filter_dict)
            .sort("created_at", -1)
            .skip(skip)
            .limit(limit)
        )
        return await cursor.to_list(length=limit)

    async def count(self, filter_dict: dict) -> int:
        return await self.collection.count_documents(filter_dict)

    async def find_by_case_number_exists(self, case_number: str) -> bool:
        doc = await self.collection.find_one(
            {"case_number": case_number}, {"_id": 1}
        )
        return doc is not None
