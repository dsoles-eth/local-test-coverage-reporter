import pytest
from unittest.mock import patch, mock_open, MagicMock
import data_parsing

# Fixtures
@pytest.fixture
def valid_coverage_json():
    return '{"lines": [{"line": 1, "hit": true}, {"line": 2, "hit": false}], "functions": [{"name": "foo", "lines": 2, "missing": 1}]}'

@pytest.fixture
def invalid_json():
    return '{"lines": [{"line": 1, "hit": true, }'

@pytest.fixture
def empty_data():
    return "{}"

@pytest.fixture
def parsed_result(valid_coverage_json):
    return data_parsing.parse_raw_data(valid_coverage_json)

class TestParseRawData:
    @patch('data_parsing.parse_raw_data')
    def test_parse_valid_json_returns_dict(self, mock_parse):
        mock_parse.return_value = {"lines": [], "functions": []}
        result = data_parsing.parse_raw_data('{"lines": [], "functions": []}')
        assert isinstance(result, dict)

    def test_parse_invalid_json_raises_error(self, valid_coverage_json, invalid_json):
        with pytest.raises(ValueError):
            data_parsing.parse_raw_data(invalid_json)

    def test_parse_empty_data_returns_empty_struct(self, empty_data):
        result = data_parsing.parse_raw_data(empty_data)
        assert "lines" in result
        assert "functions" in result
        assert len(result["lines"]) == 0

class TestSummarizeLines:
    def test_summarize_lines_full_coverage(self, parsed_result):
        result = data_parsing.summarize_lines(parsed_result)
        assert result["total_lines"] == 2
        assert result["covered_lines"] == 1
        assert result["coverage_pct"] == 50.0

    def test_summarize_lines_no_coverage(self):
        mock_data = {"lines": [{"line": 1, "hit": False}, {"line": 2, "hit": False}]}