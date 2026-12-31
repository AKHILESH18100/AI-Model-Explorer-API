from fastapi import APIRouter, Path, HTTPException, Query,Depends
from fastapi.responses import JSONResponse
from typing import Optional
from security.authentication import verify_api_key
from schemas.models import AIModel, AIModelUpdate
from storage.database import load_data, save_data

router = APIRouter()

# Welcome endpoint
@router.get("/")
def message():
    return {"message": "Welcome to AI Model Explorer"}


# Retrieve and filter models
@router.get("/models", response_model=list[AIModel])
def filter_models(
    provider: Optional[str] = Query(None),
    task: Optional[str] = Query(None),
    supports_local: Optional[bool] = Query(None),
    max_parameters: Optional[float] = Query(None, ge=0)
):
    data = load_data()
    result = []

    for model in data:
        if provider is not None:
            if model["provider"].lower() != provider.lower():
                continue

        if task is not None:
            if model["task"].lower() != task.lower():
                continue

        if supports_local is not None:
            if model["supports_local"] != supports_local:
                continue

        if max_parameters is not None:
            if model["parameters_b"] > max_parameters:
                continue

        result.append(model)

    return result


@router.get('/models/count')
def count_model():
    data = load_data()
    return {"total_models": len(data)}
# Retrieve a specific model
@router.get("/models/{model_id}", response_model=AIModel)
def specific_model(
    model_id: int = Path(
        ...,
        description="Model ID must be an integer",
        examples=[101]
    )
):
    data = load_data()

    for model in data:
        if model["model_id"] == model_id:
            return model

    raise HTTPException(
        status_code=404,
        detail="Model not found"
    )


# Search models by name
@router.get("/search", response_model=list[AIModel])
def search_by_name(name: str = Query(..., min_length=1)):
    data = load_data()
    result = []

    for model in data:
        if name.lower() in model["name"].lower():
            result.append(model)

    return result


# Sort models by parameter size
@router.get("/sort", response_model=list[AIModel])
def sort_models(
    order: str = Query("asc", description="asc or desc")
):
    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid order"
        )

    data = load_data()

    return sorted(
        data,
        key=lambda model: model["parameters_b"],
        reverse=order == "desc"
    )

@router.post('/create', dependencies=[Depends(verify_api_key)])
def add_models(aimodel:AIModel):
    data = load_data()

    
    for model in data:
        if aimodel.model_id == model['model_id']:
            raise HTTPException(status_code=409,detail='model already exixts')
    new_data = aimodel.model_dump()
    data.append(new_data)
    save_data(data)

    return JSONResponse(status_code=201,content={'message':'Model added successfully'})

#update full model data 
@router.put('/models/{model_id}', dependencies=[Depends(verify_api_key)])
def update_model(model_id:int,aimodel:AIModel):
    data = load_data()
    for index,model in enumerate(data):
        if model['model_id'] == model_id:
            if aimodel.model_id != model_id:
                raise HTTPException(status_code=400,detail={'message':f'{aimodel.model_id} and {model_id} are different'})

            updated_data = aimodel.model_dump()
            updated_data['model_id'] = model_id

            data[index] = updated_data

            save_data(data)

            return JSONResponse(status_code=200,content={'message':'updated successfully'})

            
    raise HTTPException(status_code=404,detail='Model does not exist')     

# update model partially 
@router.patch('/models/{model_id}', dependencies=[Depends(verify_api_key)])
def update(model_id:int,aimodelupdate:AIModelUpdate):
    data = load_data()
    for model in data:
        if model['model_id'] == model_id:
            updated_data = aimodelupdate.model_dump(exclude_unset=True,exclude_none=True)
            model.update(updated_data)
            save_data(data)
            return {'message':'updated successfully'}

    raise HTTPException(status_code=404,detail='Model not found')


# delete model
@router.delete(
    '/models/{model_id}',
    dependencies=[Depends(verify_api_key)]
)
def delete_model(model_id:int):
    data = load_data()
    for index,model in enumerate(data):
        if model['model_id'] == model_id:
            data.pop(index)
            save_data(data)    
            return {'message':'Deleted successfully'}

        
    raise HTTPException(status_code=404,detail='Model not found')


