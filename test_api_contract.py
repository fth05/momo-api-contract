import pytest
import requests
from pydantic import ValidationError
from schemas import ShopDetailContract

# --- Configuration & Fixtures ---

@pytest.fixture
def api_url():
    return "https://3pf.momo.com.tw/shop/app/info/detail/query/v1"

@pytest.fixture
def base_headers():
    """Provides standard headers required by the API."""
    return {
        "content-type": "application/json",
        "rc": "",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

@pytest.fixture
def valid_payload():
    """Provides a known good payload for the happy path."""
    return {
        "host": "momoshop",
        "data": {
            "entpCode": "TP0007070"
        }
    }

# --- Test Cases ---

def test_shop_detail_contract(api_url, base_headers, valid_payload):
    """
    驗證正確請求能獲得 HTTP 200，且回應結構完全符合定義的合約 (Contract)。
    """
    # Act
    response = requests.post(api_url, headers=base_headers, json=valid_payload)

    # Assert
    assert response.status_code == 200, f"Expected HTTP 200, but got {response.status_code}"

    try:
        response_data = response.json()
    except ValueError:
        pytest.fail("Response was not valid JSON.")

    try:
        # 透過 Pydantic 進行嚴格的型別與欄位校驗
        validated_contract = ShopDetailContract(**response_data)
    except ValidationError as e:
        pytest.fail(f"API Contract Validation Failed!\n{e}")

    # 針對關鍵業務邏輯進行二次確認，確保 API 狀態標記正確
    assert validated_contract.success is True, "Expected API business 'success' flag to be True"
    assert validated_contract.resultCode == "200", "Expected business 'resultCode' to be '200'"


@pytest.mark.parametrize("invalid_entp_code, expected_behavior", [
    ("", "empty string"),
    ("INVALID_9999", "non-existent store code"),
    (None, "null value")
])
def test_shop_detail_negative_cases(api_url, base_headers, invalid_entp_code, expected_behavior):
    """
    驗證核心業務主鍵 (entpCode) 異常時，API 的錯誤處理機制。
    """
    # Arrange
    payload = {
        "host": "momoshop",
        "data": {
            "entpCode": invalid_entp_code
        }
    }

    # Act
    response = requests.post(api_url, headers=base_headers, json=payload)

    # Assert
    # HTTP 200，但在 JSON body 標記失敗
    if response.status_code == 200:
        response_data = response.json()
        
        is_success = response_data.get("success")
        result_code = response_data.get("resultCode")
        
        assert not is_success or result_code != "200", \
            f"API falsely reported success for an invalid entpCode: {expected_behavior}"
    else:
        assert response.status_code in [400, 404, 500], \
            f"Unexpected HTTP status {response.status_code} for {expected_behavior}"


def test_missing_required_payload(api_url, base_headers):
    """
    驗證極端情況下（Payload 遺失或結構錯誤），API 是否能優雅降級而不會 Crash。
    """
    # Act
    response = requests.post(api_url, headers=base_headers, json={})

    # Assert
    if response.status_code == 200:
        response_data = response.json()
        assert response_data.get("success") is False, "Empty payload should not return success=True"
    else:
        assert response.status_code in [400, 500]