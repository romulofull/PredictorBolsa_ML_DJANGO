import pandas as pd
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['GET'])
def obtener_predicciones(request):

    df = pd.read_excel("predicciones.xlsx")

    
    data = df.to_dict(orient="records")
    return Response(data)