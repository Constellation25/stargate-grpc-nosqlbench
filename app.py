from fastapi import FastAPI
app=FastAPI(title='stargate-grpc-nosqlbench')
@app.get('/api/health')
def h(): return {'status':'ok','node':'stargate-grpc-nosqlbench'}
