from models.BaseDataModel import BaseDataModel
from .db_schemes import Project
from .enums.DataBaseEnum import DataBaseEnum


class ProjectModel(BaseDataModel):
    def __init__(self, db_client: object):
        super().__init__(db_client=db_client)
        self.collection = self.db_client[DataBaseEnum.COLLECTION_PROJECT_NAME.value]
    
    # Create and initialize a ProjectController instance asynchronously.
    # It creates the instance, initializes the MongoDB collection, and returns the ready-to-use instance.
    @classmethod
    async def create_instance(cls, db_client: object):
        instance = cls(db_client)
        await instance.init_collection()
        return instance   
    # Initialize the projects collection in MongoDB and create its required indexes if the collection does not exist.
    async def init_collection(self):
        all_collections = await self.db_client.list_collection_names()
        if DataBaseEnum.COLLECTION_PROJECT_NAME.value not in all_collections:
            self.collection = self.db_client[DataBaseEnum.COLLECTION_PROJECT_NAME.value]
            indexes = Project.get_indexes()
            for index in indexes:
                await self.collection.create_index(
                    index["key"],
                    name=index["name"],
                    unique=index["unique"]
                )

    # The purpose of this code is to add a new project to MongoDB and return the project after attaching its MongoDB-assigned ID.
    async def create_project(self, project: Project):
        result = await self.collection.insert_one(project.dict(by_alias=True, exclude_none=True))
        project.id = result.inserted_id
        return project

    async def get_project_or_create_one(self, project_id: str):
        # Here, we ask MongoDB to search for a document that has a `project_id` matching the value we provided
        record = await self.collection.find_one({
            "project_id": project_id
        })

        if record is None:
            # Create new project
            project = Project(project_id=project_id)
            project = await self.create_project(project=project)
            return project

        # We then convert the dictionary into a `Project` object.
        # In Python, the `**` operator unpacks a dictionary into keyword arguments.
        # As a result, instead of returning a dictionary, it returns a Pydantic object.
        return Project(**record)

    async def get_all_projects(self, page: int = 1, page_size: int = 10):

        # Count total number of documents
        total_documents = await self.collection.count_documents({})

        # Calculate total number of pages
        total_pages = total_documents // page_size

        if total_documents % page_size > 0:
            total_pages += 1

        # It is best to add `sort()` before `skip()` so that the order of the results remains consistent across pages.
        cursor = self.collection.find().sort("_id", 1).skip(
            (page - 1) * page_size
        ).limit(page_size)

        projects = []

        async for document in cursor:
            projects.append(Project(**document))

        return projects, total_pages