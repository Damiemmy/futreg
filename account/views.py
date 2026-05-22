from rest_framework.generics import CreateAPIView
from .serializers import StudentRegisterSerializer,HostRequestSerializer
from rest_framework.viewsets import ViewSet,ModelViewSet
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny,IsAuthenticated
from core.constants import UserRole
from core.models import HostRequest
from rest_framework.views import APIView
from .utils import send_verification_email

class StudentRegisterView(CreateAPIView):
    serializer_class = StudentRegisterSerializer

    def perform_create(self,serializer):
        user=serializer.save()
        verification_link= 'http://127.0.0.1:8000/verify-email/token/'
        send_verification_email(user,verification_link)

    

send_mail(
    "Test",
    "Hello",
    "your_email@gmail.com",
    ["your_email@gmail.com"],
    fail_silently=False,
)



class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:

            refresh_token = request.data["refresh"]

            token = RefreshToken(refresh_token)

            token.blacklist()

            return Response({
                "message": "Logged out successfully"
            })

        except Exception:

            return Response({
                "error": "Invalid token"
            })


class AssignUserRole(ViewSet):
    @action(detail=False,methods=['post'])
    def become_host(self,request):
        user=self.request.user
        if HostRequest.objects.filter(user=user,status='pending').exists():
            return Response({"message":"You already have a pending requests"},status=400)
        HostRequest.objects.create(user=user)
        return Response({'message':'Verification Request Submitted'})

class HostRequestViewSet(ModelViewSet):
    queryset = HostRequest.objects.all()
    serializer_class = HostRequestSerializer

    def get_permissions(self):
        if self.action in ['approve', 'reject', 'list']:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    # 🔥 APPROVE
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        host_request = self.get_object()

        if host_request.status != 'pending':
            return Response({"error": "Request already processed"}, status=400)

        host_request.status = 'approved'
        host_request.save()

        return Response({"message": "Host approved successfully"})
        # 🔥 REJECT
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        host_request = self.get_object()

        if host_request.status != 'pending':
            return Response({"error": "Request already processed"}, status=400)

        host_request.status = 'rejected'
        host_request.save()

        return Response({"message": "Host request rejected"})
   
