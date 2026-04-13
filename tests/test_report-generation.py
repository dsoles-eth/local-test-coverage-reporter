import pytest
from unittest.mock import Mock, patch, MagicMock, mock_open
import io
import sys
from report_generation import (
    fetch_coverage_data,
    generate_html_report,
    generate_console_report,
    validate_coverage_data
)


@pytest.fixture
def valid_coverage_data():
    return {
        "total_lines": 100,
        "covered_lines": 85,
        "uncovered_lines": 15,
        "coverage_percentage": 85.0,
        "files": ["src/main.py", "src/utils.py"],
        "status": "pass"
    }


@pytest.fixture
def invalid_coverage_data():
    return {
        "total_lines": None,
        "status": "error"
    }


@pytest.fixture
def mock_api_response():
    return MagicMock(
        status_code=200,
        json=lambda: {"total_lines": 500, "coverage": 90.0}
    )


class TestCoverageFetcher:

    @patch('report_generation.requests.get')
    def test_fetch_coverage_data_success(self, mock_get, valid_coverage_data):
        valid_coverage_data = valid_coverage_data
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = valid_coverage_data
        mock_get.return_value = mock_response
        
        result = fetch_coverage_data("https://example.com/api/coverage")
        
        assert result == valid_coverage_data
        mock_get.assert_called_once_with("https://example.com/api/coverage")

    @patch('report_generation.requests.get')
    def test_fetch_coverage_data_http_error(self, mock_get):
        mock_get.side_effect = Exception("Connection timeout")
        
        with pytest.raises(Exception):
            fetch_coverage_data("https://example.com/api/coverage")
            
        mock_get.assert_called_once()

    @patch('report_generation.requests.get')
    def test_fetch_coverage_data_unauthorized(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 401
        mock_response.raise_for_status.side_effect = Exception("Unauthorized")
        mock_get.return_value = mock_response
        
        with pytest.raises(Exception):
            fetch_coverage_data("https://api.example.com/coverage")
            
        mock_get.assert_called_once()


class TestHtmlReportGeneration:

    @patch('builtins.open')
    def test_generate_html_report_success(self, mock_file, valid_coverage_data):
        html_content = generate_html_report(valid_coverage_data)
        
        assert isinstance(html_content, str)
        assert "Coverage Report" in html_content
        assert "85.0" in html_content

    @patch('builtins.open')
    def test_generate_html_report_empty_data(self, mock_file, invalid_coverage_data):
        with pytest.warns(UserWarning):
            generate_html_report(invalid_coverage_data)
        
        # Should still produce basic structure or handle gracefully
        assert True

    @patch('builtins.open')
    def test_generate_html_report_custom_output_path(self, mock_file, valid_coverage_data):
        path = "/tmp/test_report.html"
        generate_html_report(valid_coverage_data, output_path=path)
        
        mock_file.assert_called()
        assert mock_file.call_args[0][0] == path


class TestConsoleReportGeneration:

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_generate_console_report_success(self, mock_stdout, valid_coverage_data):
        result = generate_console_report(valid_coverage_data)
        output = mock_stdout.getvalue()
        
        assert "100" in output
        assert "85" in output
        assert "15" in output

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_generate_console_report_invalid_data(self, mock_stdout, invalid_coverage_data):
        with pytest.warns(UserWarning):
            generate_console_report(invalid_coverage_data)
            
        output = mock_stdout.getvalue()
        assert "Error" in output or "Warning" in output

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_generate_console_report_verbose_mode(self, mock_stdout, valid_coverage_data):
        generate_console_report(valid_coverage_data, verbose=True)
        output = mock_stdout.getvalue()
        
        assert "Files" in output or "src/" in output


class TestDataValidation:

    def test_validate_coverage_data_valid(self, valid_coverage_data):
        result = validate_coverage_data(valid_coverage_data)
        assert result is True

    def test_validate_coverage_data_missing_fields(self, invalid_coverage_data):
        with pytest.raises(ValueError):
            validate_coverage_data(invalid_coverage_data)
        
        try:
            validate_coverage_data(invalid_coverage_data)
            assert False
        except ValueError:
            pass

    def test_validate_coverage_data_invalid_types(self, invalid_coverage_data):
        invalid_coverage_data["total_lines"] = "not a number"
        try:
            validate_coverage_data(invalid_coverage_data)
            assert False
        except (TypeError, ValueError):
            pass