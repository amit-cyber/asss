from django.shortcuts import render

class UploadSAPView(TenantScopedMixin, APIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        ekko_file = request.FILES.get("file")
        ekpo_file = request.FILES.get("ekpo_file") 

        if not ekko_file:
            return Response({"error": "file is required."}, status=400)

        ekko_content = ekko_file.read()
        ekpo_content = ekpo_file.read() if ekpo_file else None

        batch = ingest_csv(
            tenant=self.get_tenant(),
            user=request.user,
            source=IngestionBatch.SOURCE_SAP,
            file_content=ekko_content,
            ekpo_content=ekpo_content,   
            original_filename=ekko_file.name,
        )
        return Response(IngestionBatchSerializer(batch).data, status=201)