from unittest.mock import Mock

import pytest
import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


class TestApiClientData:
    def test_withdraw_returns_the_successful_http_response(self, monkeypatch):
        response = Mock(spec=requests.Response)
        response.text = "0|1|withdrawn"
        post = Mock(return_value=response)
        monkeypatch.setattr(requests, "post", post)

        result = ApiClient("https://example.test").withdraw("account", 123, 10.0)

        assert result.code == OperationResponse.SUCCEED
        assert result.body == "withdrawn"
        assert post.call_args.args == ("https://example.test/account/withdraw",)
        assert post.call_args.kwargs["json"] == {
            "login": "account",
            "session": 123,
            "amount": 10.0,
        }

    @pytest.mark.parametrize("amount_argument", ["amount", "balance"])
    def test_deposit_uses_tls_validation_and_a_finite_timeout(
        self, monkeypatch, amount_argument
    ):
        response = Mock(spec=requests.Response)
        response.text = "0"
        post = Mock(return_value=response)
        monkeypatch.setattr(requests, "post", post)

        result = ApiClient("https://example.test").deposit(
            "account", 123, **{amount_argument: 10.0}
        )

        assert result.code == OperationResponse.SUCCEED
        assert post.call_args.kwargs["json"]["amount"] == 10.0
        assert post.call_args.kwargs.get("verify", True) is True
        assert 0 < post.call_args.kwargs["timeout"] < float("inf")

    def test_roundtrip_of_a_structured_response_body(self):
        body = {"balance": 4.5, "tags": ["current"]}
        response = OperationResponse(OperationResponse.SUCCEED, body)

        restored = OperationResponse.from_string(response.to_result_string())

        assert restored.code == OperationResponse.SUCCEED
        assert restored.body == body

    def test_registration_and_logout_accept_zero_session(self):
        source = Mock(spec=ApiClient)
        source.register.return_value = OperationResponse(OperationResponse.SUCCEED, 0)
        source.logout.return_value = OperationResponse(OperationResponse.SUCCEED)
        client = Client(source, source)

        account = client.register("account", "example")

        assert account is not None
        assert account.active_session == 0
        assert client.logout(account)
        source.logout.assert_called_once_with("account", 0)
