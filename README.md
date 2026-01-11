# deployment_jan1125
Summarization and classification given a user can pass any text using openai llms and streamlit

Step 1: create a folder in your system. Open the folder using VScode or Pycharm any other editor.

Step 2: Navigate to the terminal and run the following command
```bash
git clone <repo_name>
```
Step 3: Create an app.py file that can Summarization and classification given a user can pass any text using openai llms and streamlit

## follow the steps as per the app.py
# Navigate to this for more information: https://platform.openai.com/docs/quickstart
fetch the api key from openai website. and than use the command
```bash
export OPENAI_API_KEY="openai key"
```

Step 4: run streamlit with the app.py to see in the browser. Go to the terminal and install the libraries


```bash
pip install -r requirements.txt
streamlit run app.py
```

Step 5: test the changes in the local. push the changes to the repository
```bash
git add .
git commit -m "added app.py and requirements.txt and checked the changes in local"
git push -u origin main
```

Step 6: Sign in to AWS account - sign in to console - click on ec2 server in the left top menu - click on launch instance
Step 7: Follow the steps as pe the creation of server. check the os and memory and add a security rule to allow the port 8501
```bash
git clone <<repo_name>>
sudo apt update

sudo apt install -y python3-full python3-venv
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
export OPENAI_API_KEY="openai key"
streamlit run app.py
```
