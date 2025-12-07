from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductFullSerializer, ProductLiteSerializer
from .utils import is_system_under_load

class AdaptiveProductView(APIView):
    def get(self, request):
        products = Product.objects.all()

        # Auto switch based on system load
        if is_system_under_load():
            serializer = ProductLiteSerializer(products, many=True)
            mode = "LITE_MODE"
        else:
            serializer = ProductFullSerializer(products, many=True)
            mode = "FULL_MODE"

        return Response({
            "mode": mode,
            "results": serializer.data
        })
