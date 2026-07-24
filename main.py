from auth import login
from api import get_jobs

if __name__ == "__main__":
    token = login()
    jobs = get_jobs(token)
    print(jobs)