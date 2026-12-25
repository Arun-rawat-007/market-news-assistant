import subprocess,sys,uvicorn
p=subprocess.Popen([sys.executable,'feed/server.py'])
try:uvicorn.run('app:app',host='127.0.0.1',port=8000)
finally:p.terminate();p.wait()
