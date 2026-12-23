"""
STEP 2 - My corrected version, after testing the AI's code WITHOUT AI assistance
and finding the bug described in 4_notes.md.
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

        # FIX 1: check required fields are present before doing anything else,
        # so missing fields return a clean 400 instead of failing later.
        if not customer_name or not item or quantity in (None, ''):
            return Response(
                {"error": "customer_name, item, and quantity are all required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # FIX 2: safely attempt the int conversion. A non-numeric quantity
        # (e.g. "two") now returns HTTP 400 with a clear message instead of
        # crashing with an unhandled HTTP 500.
        try:
            quantity = int(quantity)
        except (TypeError, ValueError):
            return Response(
                {"error": "Quantity must be a valid integer."},
                status=status.HTTP_400_BAD_REQUEST,
            )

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
