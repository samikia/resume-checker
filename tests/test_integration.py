"""Integration tests: extract_all end-to-end on synthetic data."""

import pytest
from pathlib import Path

from resume_checker import extract_all
from resume_checker.extractors import (
    extract_name,
    extract_phone,
    extract_email,
    calculate_experience_years,
    extract_education_field,
    extract_skills,
)


class TestExtractAll:
    """End-to-end tests using extract_all on a generated fake PDF."""

    def test_extract_all_returns_all_keys(self, sample_pdf):
        result = extract_all(sample_pdf)
        expected_keys = {"file_name", "name", "phone", "email",
                         "experience_years", "education_field", "skills", "file_path"}
        assert set(result.keys()) == expected_keys

    def test_extract_all_file_name(self, sample_pdf):
        result = extract_all(sample_pdf)
        assert result["file_name"].endswith(".pdf")

    def test_extract_all_file_path(self, sample_pdf):
        result = extract_all(sample_pdf)
        assert Path(result["file_path"]).exists()

    def test_extract_all_experience_is_numeric(self, sample_pdf):
        result = extract_all(sample_pdf)
        assert isinstance(result["experience_years"], (int, float))

    def test_extract_all_values(self, sample_pdf):
        result = extract_all(sample_pdf)
        assert result["email"] == "sample.person@gmail.com"
        assert result["phone"] == "09120000001"
        assert result["experience_years"] == 4.0


class TestSampleResumesFullExtraction:
    """Verify all extractors produce reasonable results on synthetic resumes."""

    def test_overlapping_full(self, sample_texts):
        text = sample_texts["overlapping"]
        assert extract_name(text) is not None
        assert "gmail" in extract_email(text)
        assert extract_phone(text) is not None
        assert calculate_experience_years(text) == 4.0

    def test_summary_resume_full(self, sample_texts):
        text = sample_texts["summary"]
        assert calculate_experience_years(text) == 5.0
        assert extract_email(text) is not None

    def test_no_dates_full(self, sample_texts):
        text = sample_texts["no_dates"]
        assert extract_name(text) is not None
        assert calculate_experience_years(text) == 0.0
        assert extract_phone(text) is not None

    def test_seasonal_full(self, sample_texts):
        text = sample_texts["seasonal"]
        assert extract_name(text) is not None
        assert "gmail" in extract_email(text)
        assert calculate_experience_years(text) == 5.0

    def test_since_year_full(self, sample_texts):
        text = sample_texts["since_year"]
        assert extract_name(text) is not None
        assert extract_email(text) is not None
        assert extract_phone(text) is not None
        assert calculate_experience_years(text) == 8.0


class TestExtractorImports:
    """Verify all public APIs are importable."""

    def test_extractors_package(self):
        from resume_checker.extractors import (
            extract_name,
            extract_phone,
            extract_email,
            calculate_experience_years,
            extract_education_field,
            extract_skills,
        )
        assert callable(extract_name)
        assert callable(extract_phone)
        assert callable(extract_email)
        assert callable(calculate_experience_years)
        assert callable(extract_education_field)
        assert callable(extract_skills)

    def test_top_level_extract_all(self):
        from resume_checker import extract_all
        assert callable(extract_all)
