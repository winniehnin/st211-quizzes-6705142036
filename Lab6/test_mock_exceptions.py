import pytest
from unittest.mock import Mock
from payment import OrderProcessor, PaymentGateway


def test_handles_gateway_failure():
    gateway = Mock(spec=PaymentGateway)
    gateway.charge.side_effect = ConnectionError("Network down")
    processor = OrderProcessor(gateway)

    with pytest.raises(ConnectionError, match="Network down"):
        processor.process(100)