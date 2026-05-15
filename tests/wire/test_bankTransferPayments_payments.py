import datetime

from .conftest import get_client, verify_request_count

from payroc import (
    BankTransferCustomer,
    BankTransferPaymentRequestOrder,
    BankTransferRequestBreakdown,
    ContactMethod_Email,
    CustomField,
    SchemasCredentialOnFile,
    TaxRate,
    Tip,
)
from payroc.bank_transfer_payments.payments import (
    BankTransferPaymentRequestPaymentMethod_Ach,
    RepresentmentPaymentMethod_Ach,
)


def test_bankTransferPayments_payments_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "bank_transfer_payments.payments.list_.0"
    client = get_client(test_id)
    client.bank_transfer_payments.payments.list(
        processing_terminal_id="1234001",
        order_id="OrderRef6543",
        name_on_account="Sarah%20Hazel%20Hopper",
        last_4="7890",
        type=["payment"],
        status=["ready"],
        date_from=datetime.datetime.fromisoformat("2024-07-01T00:00:00+00:00"),
        date_to=datetime.datetime.fromisoformat("2024-07-31T23:59:59+00:00"),
        settlement_state="settled",
        settlement_date=datetime.date.fromisoformat("2024-07-15"),
        payment_link_id="JZURRJBUPS",
        before="2571",
        after="8516",
        limit=1,
    )
    verify_request_count(
        test_id,
        "GET",
        "/bank-transfer-payments",
        {
            "processingTerminalId": "1234001",
            "orderId": "OrderRef6543",
            "nameOnAccount": "Sarah%20Hazel%20Hopper",
            "last4": "7890",
            "type": "payment",
            "status": "ready",
            "dateFrom": "2024-07-01T00:00:00Z",
            "dateTo": "2024-07-31T23:59:59Z",
            "settlementState": "settled",
            "settlementDate": "2024-07-15",
            "paymentLinkId": "JZURRJBUPS",
            "before": "2571",
            "after": "8516",
            "limit": "1",
        },
        1,
    )


def test_bankTransferPayments_payments_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "bank_transfer_payments.payments.create.0"
    client = get_client(test_id)
    client.bank_transfer_payments.payments.create(
        idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9324",
        processing_terminal_id="1234001",
        order=BankTransferPaymentRequestOrder(
            order_id="OrderRef6543",
            description="Large Pepperoni Pizza",
            amount=4999,
            currency="USD",
            breakdown=BankTransferRequestBreakdown(
                subtotal=4347,
                tip=Tip(
                    type="percentage",
                    percentage=10,
                ),
                taxes=[
                    TaxRate(
                        type="rate",
                        rate=5,
                        name="Sales Tax",
                    )
                ],
            ),
        ),
        customer=BankTransferCustomer(
            notification_language="en",
            contact_methods=[
                ContactMethod_Email(
                    value="jane.doe@example.com",
                )
            ],
        ),
        credential_on_file=SchemasCredentialOnFile(
            tokenize=True,
        ),
        payment_method=BankTransferPaymentRequestPaymentMethod_Ach(
            name_on_account="Shara Hazel Hopper",
            account_number="1234567890",
            routing_number="123456789",
        ),
        custom_fields=[
            CustomField(
                name="yourCustomField",
                value="abc123",
            )
        ],
    )
    verify_request_count(test_id, "POST", "/bank-transfer-payments", None, 1)


def test_bankTransferPayments_payments_retrieve() -> None:
    """Test retrieve endpoint with WireMock"""
    test_id = "bank_transfer_payments.payments.retrieve.0"
    client = get_client(test_id)
    client.bank_transfer_payments.payments.retrieve(
        payment_id="M2MJOG6O2Y",
    )
    verify_request_count(test_id, "GET", "/bank-transfer-payments/M2MJOG6O2Y", None, 1)


def test_bankTransferPayments_payments_represent() -> None:
    """Test represent endpoint with WireMock"""
    test_id = "bank_transfer_payments.payments.represent.0"
    client = get_client(test_id)
    client.bank_transfer_payments.payments.represent(
        payment_id="M2MJOG6O2Y",
        idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9324",
        payment_method=RepresentmentPaymentMethod_Ach(
            name_on_account="Shara Hazel Hopper",
            account_number="1234567890",
            routing_number="123456789",
        ),
    )
    verify_request_count(test_id, "POST", "/bank-transfer-payments/M2MJOG6O2Y/represent", None, 1)
