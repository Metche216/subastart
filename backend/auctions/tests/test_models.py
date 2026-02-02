import pytest
from auctions.models import Auction
from decimal import Decimal
from django.utils import timezone
from datetime import timedelta

@pytest.mark.django_db
def test_create_auction():
    start_time = timezone.now()
    end_time = start_time + timedelta(hours=1)

    auction = Auction.objects.create(
        title="Test Art",
        starting_bid=Decimal("100.00"),
        reserve_price=Decimal("200.00"),
        end_time=end_time
    )

    assert auction.starting_bid == Decimal("100.00")
    assert auction.reserve_price == Decimal("200.00")
    assert auction.current_highest_bid is None
    assert auction.end_time == end_time
    assert str(auction) == "Test Art"
