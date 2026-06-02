
from fastapi import FastAPI, UploadFile, File, HTTPException
from prometheus_client import Counter, generate_latest
from fastapi.responses import Response, FileResponse
import os, uuid, json

app = FastAPI(title="Distributed Object Storage")

UPLOADS="data"
META="metadata.json"

os.makedirs(UPLOADS, exist_ok=True)

UPLOAD_COUNTER = Counter("uploads_total","Total uploads")

if not os.path.exists(META):
    with open(META,"w") as f:
        json.dump({},f)

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    fid=str(uuid.uuid4())
    path=os.path.join(UPLOADS,fid+"_"+file.filename)
    with open(path,"wb") as f:
        f.write(await file.read())

    with open(META) as f:
        meta=json.load(f)

    meta[fid]={"filename":file.filename,"path":path}

    with open(META,"w") as f:
        json.dump(meta,f,indent=2)

    UPLOAD_COUNTER.inc()
    return {"file_id":fid}

@app.get("/download/{file_id}")
def download(file_id:str):
    with open(META) as f:
        meta=json.load(f)

    if file_id not in meta:
        raise HTTPException(status_code=404)

    return FileResponse(meta[file_id]["path"])

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
