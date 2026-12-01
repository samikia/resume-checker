from datetime import datetime
from pathlib import Path

import pytest

# Synthetic resume texts. All names, emails and phone numbers are fake.
# Never add real candidates' resumes or data to this repository.
SINCE_YEAR = datetime.now().year - 8

SAMPLE_TEXTS: dict[str, str] = {
    # Two overlapping date ranges in the work section → merged to 4 years
    "overlapping": (
        "Sample Person\n"
        "Backend Developer\n"
        "sample.person@gmail.com\n"
        "09120000001\n"
        "Work Experience\n"
        "Backend Developer, Example Co\n"
        "April 2019 - May 2023\n"
        "Freelance Developer\n"
        "March 2020 - Dec 2022\n"
        "Education\n"
        "BSc Computer Engineering\n"
        "2014 - 2018\n"
    ),
    # Explicit "N years of experience" in the summary
    "summary": (
        "Test Candidate\n"
        "Software engineer with 5 years of experience in Python.\n"
        "test.candidate@example.com\n"
        "Work Experience\n"
        "Developer\n"
        "2015 - 2017\n"
    ),
    # No date ranges at all → 0 years
    "no_dates": (
        "Demo Applicant\n"
        "Software Engineer\n"
        "09120000002\n"
        "Skills: Python, Node.js\n"
    ),
    # Seasonal date format
    "seasonal": (
        "Example Applicant\n"
        "Frontend Developer\n"
        "example.applicant@gmail.com\n"
        "Work Experience\n"
        "Frontend Developer, Sample Studio\n"
        "Winter 2018 - Summer 2023\n"
    ),
    # "Since YYYY" in the summary (relative to the current year → 8 years)
    "since_year": (
        "Fake Engineer\n"
        f"Working as a DevOps engineer since {SINCE_YEAR}.\n"
        "fake.engineer@example.com\n"
        "09120000003\n"
    ),
}


@pytest.fixture(scope="session")
def sample_texts() -> dict[str, str]:
    """Synthetic resume texts keyed by scenario name."""
    return SAMPLE_TEXTS


@pytest.fixture
def sample_pdf(tmp_path: Path) -> Path:
    """Generate a small fake resume PDF in a temp dir."""
    fitz = pytest.importorskip("fitz")
    pdf_path = tmp_path / "sample_resume.pdf"
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), SAMPLE_TEXTS["overlapping"], fontsize=11)
    doc.save(pdf_path)
    doc.close()
    return pdf_path
