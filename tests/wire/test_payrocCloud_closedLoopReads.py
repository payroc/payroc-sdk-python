from .conftest import get_client, verify_request_count


def test_payrocCloud_closedLoopReads_retrieve() -> None:
    """Test retrieve endpoint with WireMock"""
    test_id = "payroc_cloud.closed_loop_reads.retrieve.0"
    client = get_client(test_id)
    client.payroc_cloud.closed_loop_reads.retrieve(
        closed_loop_read_id="JDN4ILZB0T",
    )
    verify_request_count(test_id, "GET", "/closed-loop-reads/JDN4ILZB0T", None, 1)
