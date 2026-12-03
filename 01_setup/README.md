# Getting started with Climate DT data

## 1. Creating your environment
### 1.1 Using pip

Create a virtual environment, activate and install packages 
```shell
python3 -m venv climatedt_dataacces
source climatedt_dataacces/bin/activate
```
#### Upgrade packaging tools
```shell
pip install --upgrade pip setuptools wheel
```

#### Install the tested environment
```shell
pip install -r requirements.txt
```
### 1.2 Authenticate with DESP
```shell
wget https://raw.githubusercontent.com/destination-earth-digital-twins/polytope-examples/refs/heads/main/desp-authentication.py
python3 desp-authentication.py
```
#### The authentication token will be stored and automatically discovered by Polytope in:
```shell
~/.polytopeapirc
```
