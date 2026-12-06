from fastapi import FastAPI, APIRouter, Depends, UploadFile, status, Request
from fastapi.responses import JSONResponse
import os
from helpers.config import get_settings, Settings
from controllers import DataController, ProjectController, ProcessController
import aiofiles
from models import ResponseSignal
import logging
from .schemes.data import ProcessRequest
from models.ProjectModel import ProjectModel
from models.ChunkModel import ChunkModel
from models.db_schemes import DataChunk

logger = logging.getLogger('uvicorn.error')

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1", "data"],
)

@data_router.post("/upload/{project_id}")
async def upload_data(request: Request, project_id: str, file: UploadFile,
                      app_settings: Settings = Depends(get_settings)):
        
    
    project_model = await ProjectModel.create_instance(
        db_client=request.app.db_client
    )  


    project=await project_model.get_project_or_create_one(
        project_id=project_id
    ) 


    # validate the file properties
    data_controller = DataController()

    is_valid, result_signal = data_controller.validate_uploaded_file(file=file)

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal": result_signal
            }
        )

    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path, file_id = data_controller.generate_unique_filepath(
        orig_file_name=file.filename,
        project_id=project_id
    )

    try:
        async with aiofiles.open(file_path, "wb") as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e:

        logger.error(f"Error while uploading file: {e}")

        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal": ResponseSignal.FILE_UPLOAD_FAILED.value
            }
        )

    return JSONResponse(
            content={
                "signal": ResponseSignal.FILE_UPLOAD_SUCCESS.value,
                "file_id": file_id
                # "project_id": str(project.id)
            }
        )



# Define a POST endpoint to process a file for a specific project.
@data_router.post("/process/{project_id}")

# Define an asynchronous endpoint that receives the request, project ID, and processing parameters.
async def process_endpoint(request: Request, project_id: str, process_request: ProcessRequest):

    # Get the ID of the file that needs to be processed.
    file_id = process_request.file_id

    # Get the maximum size of each chunk.
    chunk_size = process_request.chunk_size

    # Get the number of overlapping characters between consecutive chunks.
    overlap_size = process_request.overlap_size

    # Get the flag that determines whether existing project chunks should be deleted.
    do_reset = process_request.do_reset

    # Create a ProjectModel instance and pass the MongoDB database client.
    project_model = await ProjectModel.create_instance(
        db_client=request.app.db_client
    )

    # Retrieve the project from MongoDB or create it if it does not exist.
    project = await project_model.get_project_or_create_one(
        project_id=project_id
    )
    # The ProcessController is responsible for file-processing operations, 
    # such as reading the content and splitting it into chunks.
    # Create a ProcessController instance for the specified project.
    process_controller = ProcessController(project_id=project_id)

    # Retrieve the content of the uploaded file using its file ID.
    file_content = process_controller.get_file_content(file_id=file_id)

    # Split the file content into smaller chunks using the specified chunk size and overlap.
    file_chunks = process_controller.process_file_content(
        file_content=file_content,
        file_id=file_id,
        chunk_size=chunk_size,
        overlap_size=overlap_size
    )

    # Check whether the processing returned no chunks.
    if file_chunks is None or len(file_chunks) == 0:

        # Return a 400 Bad Request response if processing failed or produced no chunks.
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                # Return the signal indicating that file processing failed.
                "signal": ResponseSignal.PROCESSING_FAILED.value
            }
        )
    # I will iterate through each chunk, extract the elements present in `DataChunk`, store them in `file_chunks_records`,
    #  and then save them using `no_records = await chunk_model.insert_many_chunks(chunks=file_chunks_records)`
    # which will store them in the database.
    # Create a list of DataChunk objects from the processed file chunks.
    file_chunks_records = [

        # Create a DataChunk object containing the chunk information.
        DataChunk(
            # Store the actual text content of the current chunk.
            chunk_text=chunk.page_content,

            # Store the metadata associated with the current chunk.
            chunk_metadata=chunk.metadata,

            # Assign a sequential order number to the current chunk, starting from 1.
            chunk_order=i+1,

            # Associate the current chunk with the project's database ID.
            chunk_project_id=project.id,
        )

        # Iterate through all chunks and get both the index and the chunk object.
        for i, chunk in enumerate(file_chunks)
    ]

    # Create a ChunkModel instance to perform database operations on chunks.
    chunk_model = await ChunkModel.create_instance(
        db_client=request.app.db_client
    )

    # Check whether the reset option is enabled.
    if do_reset == 1:

        # Delete all existing chunks associated with the current project.
        _ = await chunk_model.delete_chunks_by_project_id(
            project_id=project.id
        )

    # Insert all generated chunk records into MongoDB and get the number of chunks processed.
    no_records = await chunk_model.insert_many_chunks(chunks=file_chunks_records)

    # Return a JSON response containing the processing status and inserted chunk count.
    return JSONResponse(
        content={
            # Return the signal indicating that file processing succeeded.
            "signal": ResponseSignal.PROCESSING_SUCCESS.value,

            # Return the number of chunks processed for insertion.
            "inserted_chunks": no_records
        }
    )