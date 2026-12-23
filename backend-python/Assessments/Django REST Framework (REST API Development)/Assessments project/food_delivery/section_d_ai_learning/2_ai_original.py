"""
STEP 1 - AI's original solution (first draft, BEFORE manual testing/debugging).
This is what the AI produced from the prompt in 1_prompt.md.
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Order


class PlaceOrderAPIView(APIView):
    def post(self, request):
        customer_name = request.data.get('customer_name')
        item = request.data.get('item')
        quantity = request.data.get('quantity')

        # BUG: quantity is cast to int() with no try/except. If the client sends
        # a non-numeric value (e.g. "two", "", or omits it -> None), int() raises
        # ValueError / TypeError, which is NOT caught anywhere -> Django returns
        # an unhandled HTTP 500 Internal Server Error instead of a clean 400.
        quantity = int(quantity)

        if quantity <= 0:
            return Response(
                {"error": "Quantity must be a positive integer."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        order = Order.objects.create(
            customer_name=customer_name,
            item=item,
            quantity=quantity,
        )
        return Response(
            {
                "id": order.id,
                "customer_name": order.customer_name,
                "item": order.item,
                "quantity": order.quantity,
            },
            status=status.HTTP_201_CREATED,
        )
