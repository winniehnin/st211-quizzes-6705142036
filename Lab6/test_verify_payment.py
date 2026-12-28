import pytest
from unittest.mock import Mock
from payment import OrderProcessor, PaymentGateway


def test_processor_charges_correct_amount():
    gateway = Mock(spec=PaymentGateway)
    gateway.charge.return_value = "OK"
    processor = OrderProcessor(gateway)

    processor.process(250)

    gateway.charge.assert_called_once_with(250)


def test_processor_does_not_charge_on_invalid():
    gateway = Mock(spec=PaymentGateway)
    processor = OrderProcessor(gateway)

    with pytest.raises(ValueError, match="Amount must be positive"):
        processor.process(-10)

    gateway.charge.assert_not_called()