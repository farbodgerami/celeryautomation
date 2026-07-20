 


FROM python:3.13-slim

RUN pip install pip --upgrade 
 
WORKDIR /app
COPY requirements.txt /app
RUN pip install -r requirements.txt 
# RUN pip install -U channels["daphne"]
COPY . /app
EXPOSE 8000 
 
CMD ["daphne", "backend.routing:application","-b","0.0.0.0","-p","8000"]


