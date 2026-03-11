import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone


MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "legal_case_management_db"

USERS = [
    {
        "name": "Admin User",
        "email": "admin@test.com",
        "password": "Admin@123",
        "role": "admin",
    },
    {
        "name": "Sarah Mitchell",
        "email": "attorney@test.com",
        "password": "Attorney@123",
        "role": "attorney",
    },
    {
        "name": "James Parker",
        "email": "paralegal@test.com",
        "password": "Paralegal@123",
        "role": "paralegal",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[MONGO_DB_NAME]

    # Seed users
    user_ids = {}
    for user_data in USERS:
        existing = await db.users.find_one({"email": user_data["email"]})
        if existing:
            print(f"  User '{user_data['email']}' already exists, skipping.")
            user_ids[user_data["role"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {
            "name": user_data["name"],
            "email": user_data["email"],
            "password": bcrypt.hashpw(user_data["password"].encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
            "role": user_data["role"],
            "created_at": now,
            "updated_at": now,
        }
        result = await db.users.insert_one(doc)
        user_ids[user_data["role"]] = str(result.inserted_id)
        print(f"  Created user: {user_data['email']} / {user_data['password']}")

    # Seed cases
    cases = [
        {
            "case_number": "CASE-20260301-0001",
            "title": "Smith vs. Johnson — Property Dispute",
            "client_name": "Robert Smith",
            "case_type": "property",
            "description": "Dispute over boundary lines between adjacent properties at 42 Oak Street. Client claims neighbor's new fence encroaches 3 feet into his property.",
            "assigned_attorney": "Sarah Mitchell",
            "status": "active",
            "filing_date": "2026-03-01",
            "created_by": user_ids.get("attorney", ""),
            "created_by_name": "Sarah Mitchell",
            "version": 1,
        },
        {
            "case_number": "CASE-20260302-0001",
            "title": "Davis Family Trust Establishment",
            "client_name": "Margaret Davis",
            "case_type": "family",
            "description": "Client wishes to establish a family trust to manage estate assets valued at approximately $2.5M for three minor children.",
            "assigned_attorney": "Sarah Mitchell",
            "status": "open",
            "filing_date": "2026-03-02",
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 1,
        },
        {
            "case_number": "CASE-20260303-0001",
            "title": "Greenfield Corp — Merger Compliance Review",
            "client_name": "Greenfield Corporation",
            "case_type": "corporate",
            "description": "Legal review and compliance assessment for proposed merger between Greenfield Corp and Eastwood Industries. Due diligence required.",
            "assigned_attorney": "Sarah Mitchell",
            "status": "pending",
            "filing_date": "2026-03-03",
            "created_by": user_ids.get("attorney", ""),
            "created_by_name": "Sarah Mitchell",
            "version": 1,
        },
        {
            "case_number": "CASE-20260304-0001",
            "title": "State vs. Williams — DUI Defense",
            "client_name": "Thomas Williams",
            "case_type": "criminal",
            "description": "Client charged with DUI on March 4th. BAC recorded at 0.09%. First offense. Client requests defense representation.",
            "assigned_attorney": "Sarah Mitchell",
            "status": "active",
            "filing_date": "2026-03-04",
            "created_by": user_ids.get("attorney", ""),
            "created_by_name": "Sarah Mitchell",
            "version": 1,
        },
        {
            "case_number": "CASE-20260305-0001",
            "title": "Anderson vs. City of Springfield — Civil Rights",
            "client_name": "Lisa Anderson",
            "case_type": "civil",
            "description": "Client alleges wrongful termination from city employment based on discrimination. Seeking damages and reinstatement.",
            "assigned_attorney": "Sarah Mitchell",
            "status": "closed",
            "filing_date": "2026-01-15",
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 2,
        },
    ]

    for case in cases:
        existing = await db.cases.find_one(
            {"case_number": case["case_number"]}
        )
        if existing:
            print(f"  Case '{case['case_number']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        case["created_at"] = now
        case["updated_at"] = now
        await db.cases.insert_one(case)
        print(f"  Created case: {case['case_number']} — {case['title']}")

    print("\n--- Seed Summary ---")
    print(f"Users: {await db.users.count_documents({})}")
    print(f"Cases: {await db.cases.count_documents({})}")
    print("Seed completed successfully.")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
