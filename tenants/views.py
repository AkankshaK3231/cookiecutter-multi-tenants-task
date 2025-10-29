from rest_framework import generics, serializers
from .models import Organisation, Domain

class TenantSignUpSerializer(serializers.ModelSerializer):
    domain = serializers.CharField(write_only=True)

    class Meta:
        model = Organisation
        fields = ('name', 'domain')

    def create(self, validated_data):
        domain = validated_data.pop('domain')
        organisation = Organisation.objects.create(**validated_data)
        
        Domain.objects.create(domain=domain, tenant=organisation, is_primary=True)
        return organisation

class TenantSignUpView(generics.CreateAPIView):
    queryset = Organisation.objects.all()
    serializer_class = TenantSignUpSerializer
    permission_classes = []  
