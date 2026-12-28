jobs = [
    {"id": 1, "title": "Python Developer", "company": "Google"},
    {"id": 2, "title": "Web Developer", "company": "Microsoft"},
    {"id": 3, "title": "Data Analyst", "company": "Amazon"}
]


def get_all_jobs():
    return jobs


def search_job(title):
    return [
        job for job in jobs
        if title.lower() in job["title"].lower()
    ]


def add_job(job_id, title, company):
    job = {
        "id": job_id,
        "title": title,
        "company": company
    }
    jobs.append(job)
    return job