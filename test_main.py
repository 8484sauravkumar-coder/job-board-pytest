from main import get_all_jobs, search_job, add_job


def test_get_all_jobs():
    assert len(get_all_jobs()) >= 3


def test_search_job():
    result = search_job("Python")
    assert len(result) >= 1
    assert result[0]["title"] == "Python Developer"


def test_add_job():
    job = add_job(4, "Java Developer", "Infosys")

    assert job["title"] == "Java Developer"
    assert job["company"] == "Infosys"


def test_search_invalid_job():
    result = search_job("Doctor")
    assert result == []